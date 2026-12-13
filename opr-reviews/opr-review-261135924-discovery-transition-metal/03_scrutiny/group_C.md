# Group C: Photoemission and valence

Re-read for this group: p. 6-7, Fig. 3 (rendered), Fig. S6(b), p. 3 methods (XPS instrument), Fig. 4(c,d) for the magnetic cross-check.

### C-01: Eu2+ in the film interior

**Claim (verbatim).** "after a brief sputtering step corresponding to just 0.5 nm of etching, the Eu3+ signal vanished and Eu2+ appeared. This indicates that only the uppermost surface was oxidized to Eu3+, while almost the entire bulk of the film was stabilized as Eu 2+." (p. 6)

**Internal evidence.** Fig. 3(a): the as-received spectrum has Eu3+ 4d features near 135-142 eV; after sputtering, the Eu2+ 4d5/2 and 4d3/2 peaks near 128 and 133 eV dominate at 18.7, 9.6 and 2.4 nm remaining. Ar+ sputtering can itself reduce cations, so XPS alone does not distinguish an Eu2+ bulk from sputter reduction. An independent line exists: Eu3+ (4f6, J = 0) carries almost no moment, while the film's saturation moment is 7.9 μB per assumed Eu (Fig. 4c), and the 1/M slope in Fig. 4(d) (about 33 (μB/Eu)⁻¹ at 50 K) agrees with the value I compute for a full Eu2+ Curie constant at 0.1 T with θ = 3 K (≈33.3). Both rely on the assumed Eu density and come from a different film (on STO).

**Literature.** Not needed for the verdict.

**Alternatives.** Sputter reduction of Eu3+: inconsistent with the near-full Eu2+ moment. Eu-rich composition inflating the per-Eu moment: not excluded (A-02).

**Standard practice.** Sputter artefacts addressed by a second method (P-29, P-10): satisfied here by magnetometry, although on another film.

**Strongest reading.** As claimed: the Eu in the film interior is predominantly divalent, with an oxidised surface layer.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Oxidised Ta5+ surface

**Check.** The 19.2 nm (unsputtered) Ta 4f trace in Fig. 3(b) is a single doublet at 0 and +1.9 eV relative to Ta5+ 4f7/2, so the surface is Ta5+-dominated. Shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Ta valences from 2+ to 4+ in the film

**Claim (verbatim).** "After sputtering, although the Ta5+ peak remained, peaks corresponding to lower valence states developed significantly. These peaks are attributed to lower valence states ranging from Ta2+ to Ta4+." (p. 6; Abstract: "Ta exhibits mixed-valence states ranging from 2+ to 5+")

**Internal evidence.** Fig. 3(b) has no peak fit; the valences are labelled by three dashed lines. The two low-energy maxima of the deep spectra lie near −4.8 and −2.9 eV, separated by about 1.9 eV, the Ta 4f spin-orbit splitting, so they can be a single reduced doublet whose 4f5/2 component falls near the "Ta4+" line; equally the Ta5+ 4f5/2 component at +1.9 eV overlaps any Ta4+ 4f5/2 weight. The reduced weight grows monotonically with sputtered depth (18.2 → 16.7 → 9.6 nm remaining), which is the pattern expected if the reduction accumulates with ion dose. Ion energy, dose and charge neutralisation are not given. The control in Fig. S6(b) shows that after 2.5 nm of sputtering the insulating film has much less reduced weight than the metallic film (C-06), so the metallic film is more reduced or more reducible. Metallic conduction and n ≈ 1.1-1.3×10²² cm⁻³ (about 0.7-0.8 electrons per formula unit by my calculation from a ≈ 0.4015 nm) independently require Ta below 5+.

**Literature.** Ar+ bombardment of Ta2O5 alone produces Ta1+-Ta4+ components in Ta 4f spectra, growing with irradiation time, attributed to preferential oxygen sputtering [C-010]. Binding-energy assignments of reduced Ta differ between studies: [C-010] places Ta2+ about 4.0 eV and Ta1+ about 4.8 eV below Ta5+. The cited Ta2+ precedent is an Al-reduced KTaO3 interface measured without ion sputtering, fitted with constrained doublets, and offering vacancy clusters as one of two explanations [C-005].

**Alternatives.** Sputter-induced reduction (consistent with the depth trend; not excluded); assignment of one doublet as two valences (not excluded without a fit).

**Standard practice.** Constrained doublet fits with background (P-28), and a sputter-free depth probe (angle-resolved XPS, HAXPES) or low-damage cluster sputtering to show the reduced states are intrinsic (P-29).

**Strongest reading.** The metallic films contain Ta below 5+, and more reduced Ta than the insulating film after the same short sputter; the specific range "2+ to 4+" and the depth profile of reduced Ta are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. S6(b), p. 6, p. 9; C-010; C-005
- **Would settle it:** hard X-ray photoemission (or Ta L-edge XAS) on an unsputtered metallic film, with a constrained-doublet fit.

### C-04: Ta2+ from oxygen vacancies and Ta5+ from interstitial oxygen

**Claim (verbatim).** "Therefore, the presence of Ta2+ and Ta5+ is considered to originate from oxygen vacancies and interstitial oxygen, respectively." (p. 7)

**Internal evidence.** Asserted. Oxygen content and cation ratio were not measured (A-02), and the Ta2+ assignment is itself not established (C-03).

**Literature.** [C-005] offers oxygen-vacancy clusters as one of two possible origins of Ta2+ at an Al/KTaO3 interface.

**Alternatives.** Ta5+ from Eu deficiency (cation vacancies) or a Ta-rich minority phase; reduced Ta from sputtering [C-010].

**Standard practice.** Oxygen and cation stoichiometry measured (P-32).

**Strongest reading.** A hypothesis.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: p. 7; C-005; C-010
- **Would settle it:** oxygen and Eu:Ta stoichiometry by RBS with nuclear reaction analysis for oxygen.

### C-05: Ta2+ reported at Al/KTaO3

**Check.** [C-005] reports fitted Ta4+ and Ta2+ components after Al deposition on KTaO3 and says the Ta2+ "may be due to" Ta in the AlOx layer "or" small oxygen-vacancy clusters. The paper reports only the second possibility as the source's view.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** citing both explanations the source gives.

### C-06: Less reduced Ta in the insulating film

**Check.** Fig. S6(b), both films after 2.5 nm of sputtering: the 7.8 J/cm² film shows clear weight near −4.5 and −2.5 eV that the 1.5 J/cm² film largely lacks; Ta5+ dominates the latter. Shown, for one film each.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: High-energy deposition is essential for reduced Ta and metallicity

**Claim (verbatim).** "Therefore, the high-energy deposition is essential for metastabilizing the unusual valence state of Ta, which yields the metallic conduction." (p. 7; Summary p. 9)

**Internal evidence.** One insulating film (1.5 J/cm², 10 Hz) against metallic films (7.5-9.0 J/cm², 5 Hz) (Fig. S6). Two growth parameters changed together; the insulating film's phase and structure are not shown (no XRD); no intermediate fluence. The correlation between more reduced Ta and metallicity holds in this pair (C-06, B-08).

**Literature.** For EuMoO3 the cited work grew metallic films at 2 J/cm² and ascribed stabilisation to epitaxy [C-004]; not a contradiction, but it shows fluence alone is not the general route.

**Alternatives.** Repetition rate, a different phase or orientation in the insulating film, or different stoichiometry. Not excluded.

**Standard practice.** Vary one parameter at a time, with structural characterisation of each film (P-5, P-17).

**Strongest reading.** In this set, the film grown at low fluence and high repetition rate is insulating and less reduced than films grown at high fluence; that fluence is "essential" is not isolated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 5, p. 7, Fig. S6
- **Would settle it:** a fluence series at fixed repetition rate with XRD and transport for each film.

### C-08: PLD versus MBE EuVO3

**Claim (verbatim).** "PLD-grown EuVO3 thin films are known to exhibit higher electrical conductivity than MBE-grown ones because the fast deposition process via a non-equilibrium state promotes oxygen deficiency12." (p. 7)

**Internal evidence.** Rests on [12].

**Literature.** Only the bibliographic record of [12] could be reached [C-002]; its title calls EuVO3 a Mott insulator, which agrees with the paper's description, but the PLD comparison could not be checked.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Not judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** reading the full text of [12].

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-01, E-02), C-03 (F-01 framing), C-07
- Registry changes made in this phase: none
