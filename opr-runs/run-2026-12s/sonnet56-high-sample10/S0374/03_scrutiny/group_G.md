# Phase 3: Group G: Mechanism and significance

### G-01: Ta(2)–Se vibrations and Ta–Se states mediate the coupling

**Claim (verbatim).** "First-principles calculations identify Ta(2)–Se octahedral vibrations and Ta–Se electronic states near Fermi level as dominant channels mediating the anisotropic e–ph interaction." (Abstract; Conclusion)

**Internal evidence.** The methods list relaxation, bands, Fermi surface and harmonic phonons. No matrix elements, phonon linewidths, λ(q,ν), Eliashberg function or deformation potentials appear. The two ingredients offered are orbital-projected bands (B-05) and atom-projected phonon DOS (C-04), placed side by side.

**Literature.** None cited supplies the calculation for this material.

**Alternatives.** Coupling dominated by other displacements or other states.

**Standard practice.** P-29.

**Strongest reading.** Ta-d and Se-p states lie near E_F, and Ta(2) has some weight in the imaginary modes. Neither says which channels mediate e–ph coupling.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2.2, 2.3, SI Computational details
- **Would settle it:** DFPT electron–phonon calculation giving mode- and momentum-resolved linewidths and coupling strengths.
- **Summary:** No electron–phonon calculation was performed or reported, so no coupling channel is identified.

### G-02: e–ph coupling as the primary mechanism

**Claim (verbatim).** "Exceptionally strong and directional e–ph coupling along b-axis establishes lattice-driven electronic instability as primary mechanism underlying CDW modulation and highlights the dominance of intrachain interactions in strongly coupled Ta2NiSe7." (Abstract)

**Internal evidence.** 'Exceptionally strong' rests on λ without a comparable benchmark (F-03); 'along b' on the polarization ratio (F-04); the lattice instability at q_CDW is not in the calculation (C-02); the Raman anomalies are responses to the CDW (E-10). No nesting or susceptibility calculation tests the alternative. The gap ratio (A-07) and line asymmetry (F-12) suggest coupling but do not rank mechanisms.

**Literature.** Published work disagrees: Watson et al. point to possible nesting at 2q [C-001] and Yao et al. argue for nesting [C-002].

**Alternatives.** Nesting-related instability at 2q or q; momentum-dependent coupling not concentrated at zone centre; coupling of the q and 2q distortions.

**Standard practice.** P-8 and P-10: an exceptional claim needs a discriminating measurement.

**Strongest reading.** The CDW couples to several Raman-active phonons, so the lattice participates. That is expected for any CDW and does not rank mechanisms.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3-2.6; C-001; C-002
- **Would settle it:** Momentum-resolved phonon softening near q and 2q, with a computed e–ph coupling and susceptibility to compare.
- **Summary:** Neither the strength nor the direction of the coupling is established, and no result discriminates it from other mechanisms.

### G-03: Anharmonicity stabilizes the incommensurate phase

**Claim (verbatim).** "Despite this strong coupling, the CDW remains incommensurate, indicating that lattice anharmonicity provides an additional degree of freedom. Enhanced anharmonicity along c-axis suggests that anisotropic phonon–phonon interactions reshape the free-energy landscape and contribute to stabilizing incommensurate phase." (Abstract; Sec. 2.6; Conclusion)

**Internal evidence.** The argument is that incommensurability despite strong coupling needs another ingredient, and anharmonicity is it. Incommensurability does not by itself indicate anharmonicity. The 'enhanced anharmonicity along c' is not established (F-05). The paper writes 'suggests' and 'a possible role' in places, but the abstract also says 'indicating' and the Conclusion that the findings 'establish' the role of anharmonic interactions.

**Literature.** Tu et al. compute anharmonic melting of CDWs in 1T-TaS2 and TaSe2 [C-014, abstract], a different system and question. Ref. 52 (Inglesfield 1980) was not reached [C-023].

**Alternatives.** Incommensurate q set by the electronic susceptibility or q-dependence of the coupling; coupling between q and 2q; disorder.

**Standard practice.** P-8.

**Strongest reading.** Phonon anharmonicity is present, as in any solid; its role in fixing q is untested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6, Tables S2, S3; C-014
- **Would settle it:** Anharmonic free energy against q (for example stochastic self-consistent harmonic approximation or finite-temperature molecular dynamics) showing that q moves or locks without anharmonicity.
- **Summary:** No free-energy, lock-in or wavevector-dependent analysis connects zone-centre decay constants to incommensurability.

### G-04: Cooperative interplay governs CDW formation

**Claim (verbatim).** "These findings reveal a cooperative interplay between anisotropic e–ph coupling and lattice anharmonicity in governing CDW formation in low-dimensional quantum materials." (Abstract; Conclusion)

**Internal evidence.** The conclusion also calls the data 'direct spectroscopic evidence for the cooperative roles of electronic and lattice instabilities'; zone-centre Raman data do not measure either instability directly.

**Literature.** Nothing outside the paper establishes this interplay for Ta2NiSe7 in the sources opened.

**Alternatives.** As for G-02 and G-03.

**Standard practice.** P-11.

**Strongest reading.** Raman spectra of Ta2NiSe7 show temperature anomalies at the CDW transition that differ in visibility between polarizations.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-04, F-05, G-02, G-03
- **Basis:** paper: Abstract; Conclusion
- **Would settle it:** The analyses listed for G-02 and G-03.
- **Summary:** Both ingredients of the interplay, the directional coupling and directional anharmonicity, are not established.

### G-05: Anisotropic coupling explains more folded modes along b

**Claim (verbatim).** "This anisotropic coupling provides a natural explanation for the emergence of the larger number of zone-folded phonon modes observed below T(ICDW) along the b-axis" (Conclusion, p. 11)

**Internal evidence.** More new features are listed for E ∥ b, though the exact count is uncertain (E-02); the coupling ratio is not established (F-04).

**Literature.** Polarization selection is governed by the Raman tensors [C-019].

**Alternatives.** Ordinary intensity anisotropy, as already seen for normal modes at 300 K (D-04).

**Standard practice.** P-8.

**Strongest reading.** More new features are seen with E ∥ b than with E ∥ c.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Conclusion; Table S1; C-019
- **Would settle it:** Computed Raman intensities of folded modes in an approximant supercell for both polarizations.
- **Summary:** Which folded modes are visible in each polarization is set by Raman tensors and signal level, and no model links it to the fitted coupling.

### G-06: Anharmonic scattering destroys the CDW

**Claim (verbatim).** "above TICDW, the systematic softening is accompanied by linewidth broadening, indicating enhanced thermal fluctuations and anharmonic ph-ph interactions, which dominate the lattice dynamics and destroy the CDW phase.[11]" (Sec. 2.5, p. 9)

**Internal evidence.** The high-temperature behaviour follows ordinary two-phonon decay.

**Literature.** Ref. 11 is a calculation for 1T-TaS2 and TaSe2 [C-014].

**Alternatives.** Electronic entropy; loss of phase coherence.

**Standard practice.** P-8.

**Strongest reading.** Above T_CDW the three modes behave as ordinary anharmonic phonons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b; C-014
- **Would settle it:** A calculation or measurement isolating the role of anharmonicity in the transition.
- **Summary:** Ordinary softening and broadening above the transition occur in solids without a CDW and do not show what melts it.

## Group G summary

- Verdicts: 0 Supported, 0 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
