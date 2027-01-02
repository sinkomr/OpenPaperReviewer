# Group D: candidate states

### D-01: model matches the quarter metal

**Check.** Agreement on a single tone at nSdH = n follows from Luttinger counting for any single-pocket model, so it checks the implementation more than the parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** The calculated single tone follows nSdH = n, as the data do.

### D-02: Landau-level model misses the tones

**Check.** True of the calculation performed (Fig. 3f). Its scope is the density of states, non-interacting, one valley; see D-04 (P-29).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. S15C; Fig. 3f
- **Summary:** The mismatch is plain for the calculation done, which is of the density of states of a non-interacting model.

### D-03: toy model cannot give two flat tones

**Check.** S52 surveys the regimes of Eq. (3). The statement is explicitly limited to Onsager orbits and this model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S52
- **Summary:** Within Onsager quantization of the three-parameter model shown, no regime gives the pattern.

### D-04: breakdown does not change the exclusion

**Claim (verbatim).** "This suggests beyond-Onsager effects do not alter the above conclusions." (Sec. VI; S15C)

**Internal evidence.** The simulated frequencies are those of the density of states at the Fermi level (S15C). The measured quantity is Rxx.

**Literature.** The paper's own reference [24] states that quantum-interference oscillations "manifest themselves in transport properties like resistivity and not in thermodynamic properties", and that their thermal damping can be very weak [C-002]. A later preprint (August 2026, not peer reviewed) computes Kubo resistivity of the non-interacting R4G model at uD = 43 meV, fully polarized, and reports two nearly density-independent tones with nSdH > n from breakdown among three pockets, which it finds much weaker in the density of states [C-003].

**Alternatives.** Stark interference or breakdown among small pockets gives frequencies set by areas that can vary slowly with n. The high tones survive to 665 mK (B-04) while low ones fade, and the lower tone is non-monotonic in T (S18); both are compatible with interference, and neither proves it.

**Standard practice.** To exclude a Fermi-surface topology against breakdown, compute the measured transport coefficient (P-24).

**Strongest reading.** Breakdown as it enters the density of states of the model does not give two flat tones.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. S15C; C-002; C-003
- **Would settle it:** A transport (Kubo or semiclassical-network) calculation for the three-pocket and nematic states, compared with the measured T dependence of each tone.
- **Summary:** The calculation is of the density of states, which cannot contain interference oscillations that appear only in transport; the data are resistivity.

### D-05: candidate states excluded

**Claim (verbatim).** "The next-simplest candidate normal states suggested by our microscopic modeling (fully-polarized annular, nematic, and three-pocket states) are inconsistent with our measurements, albeit difficult to rule out entirely." (Abstract; Sec. VI)

**Internal evidence.** Onsager analysis: a fully polarized annular state gives one high tone; nematic and three-pocket orbits are not flat in n. An annulus from tones at 0.9 and 1.2 is energetically unlikely (S17). Breakdown is addressed only through D-04. The nematic Hartree-Fock states were assessed with Onsager counting only (Fig. 4d, a schematic).

**Literature.** As in D-04 [C-002, C-003]. [C-003] finds its third, low frequency near n/3; whether the data show it is unclear (weak peaks at 0.15-0.2 near the resolution limit at n = 0.45-0.47, S27).

**Alternatives.** Three-pocket with interference (open); localized reservoir or metallic Wigner crystal (raised by the paper).

**Standard practice.** Transport calculation including the symmetry breaking of each state (P-24, P-29).

**Strongest reading.** Annular, nematic and three-pocket states do not explain the tones as ordinary Onsager frequencies. The paper's own hedge, 'difficult to rule out entirely', does not carry into Sec. VI, which says they 'all fail to explain the multitone pattern'.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; Sec. S15C; C-002; C-003
- **Would settle it:** The D-04 transport calculation, including the nematic case.
- **Summary:** Holds under Onsager counting and a non-interacting density-of-states simulation; the three-pocket state is not excluded against transport interference.

### D-06: annulus density

**Check.** 1.2 - 0.9 = 0.3 (Table S1: 1.19 - 0.89 = 0.30); S26 spacing is about 0.2-0.25 for other values. The conclusion (much less than gate density) is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. VI; Table S1; Fig. S26
- **Would settle it:** State the tone values used at each n.
- **Summary:** The tones quoted, 0.9 and 1.2, differ by 0.3, not 0.2.

### D-07: no Luttinger-consistent combination

**Check.** Asserted without a table of tones and combinations. S27 has weak low-frequency peaks near nSdH/n ≈ 1/3 at several densities (0.32-0.34), so three such pockets would sum to about n if the high tones were non-elementary. This is not evidence for that state (P-26).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; Fig. S27
- **Would settle it:** Table of peak positions with uncertainties at each n, and the combinations tested.
- **Summary:** The combinations tried, tone list and tolerance are not given; weak low peaks near n/3 are not discussed.

### D-08: intervalley coherent states

**Check.** Read as a property of the Hartree-Fock model with its screening parameter; the paper draws no exclusion from it (P-29).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. S16C
- **Summary:** Reported as a calculation result and used only to leave the possibility open.

### D-09: disorder localization unlikely

**Check.** Table S1: alpha T_D = 2.5 T (CQM) against 26 and 23 T (multitone, n = 0.45). Since alpha T_D = pi m*/(e tau_q) = pi/mu_q, the quantum mobility is about 1.26 /T against 0.12-0.14 /T, independent of m*. One fit at one density. A field-dependent breakdown factor exp(-B0/B) would look the same as Dingle damping, so the difference need not be disorder; either way the argument that the reservoir adds no disorder needs it explained (P-8, P-17).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Sec. VI
- **Would settle it:** Dingle damping against n across the transition.
- **Summary:** Table S1 implies about ten times stronger damping of the multitone oscillations than in the quarter metal, which is not discussed.

### D-10: metallic Wigner crystal as a possibility

**Check.** [46] reports evidence of a metallic Wigner crystal, [47] a theory of it [C-006, C-007], and the abstract of [48] a self-doped crystal in rhombohedral pentalayer graphene [C-009]; all preprints. The paper states that further work is needed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-009
- **Summary:** Offered as a hypothesis needing theory, and the cited preprints propose such states in this material family.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none outside the group
- Registry changes made in this phase: none
