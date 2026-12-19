# Group C: Evidence for triplet conversion and the theory it leans on

### C-01: Tc suppression in the trilayers

**Check.** Fig. 1 gives zero-resistance Tc of 7.71, 7.76, 7.81, 7.93, 7.84 and 7.92 K (± 0.02 K reading) for d_Pt = 3, 5, 10, 15, 20, 25 nm, against 8.10 K for Nb/Ni, so the suppression is 0.17-0.39 K (2-4.8 %). The inset R(T) curves agree with the plotted values (e.g. 3 nm: zero resistance at about 7.72 K; Nb/Ni at about 8.11 K). One film per thickness, error bars of about ± 0.03 K not explained; the series is Nb(40 nm)/Pt/Ni(100 nm), not the device stack.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Every trilayer has a Tc 0.17-0.39 K below the Nb/Ni film, as read from Fig. 1 and its inset.

### C-02: Trend of Tc with Pt thickness

**Check.** Tc rises by about 0.2 K from 3 nm to 15 nm, then reads 7.84 K at 20 nm and 7.92 K at 25 nm; the 15-20-25 nm points scatter by 0.09 K, three times the plotted bar. "Roughly increasing" is fair for the first four points. The explanation (less exchange field from the Ni) is one of several: the Pt layer thickens, changes the Nb/Pt interface transparency and spin-flip losses, and no Nb/Pt bilayer is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** Tc against d_Pt for Nb/Pt bilayers and for Nb/Pt/Cu/Ni with a spacer, plus repeat films.
- **Summary:** Tc rises between 3 and 15 nm and is flat within scatter beyond; the exchange-field reading is not tested.

### C-03: Tc suppression as proof of triplet correlation in Pt

**Claim (verbatim).** "This observation is consistent with the earlier results[35, 36] and confirms the formation of triplet correlation in the Pt layer." (p. 2)

**Internal evidence.** Only Fig. 1. A Tc reduction of 0.17-0.39 K is the whole evidence.

**Literature.** Flokstra et al. [35] (C-006, opened): drainage by triplets gives suppression that grows monotonically with magnetic inhomogeneity, "while at collinear angles we recover the established result of the domain averaging effect with an effective Tc shift between the P and AP-state of a few mK". Their control variable is the magnetisation angle. [36] (CrO2) is a half-metal triplet source; not opened. The present Ni is single and homogeneous on the scale the paper shows, and no angle or field dependence of Tc is measured.

**Alternatives.** A normal metal against Nb suppresses Tc by the ordinary inverse proximity effect, and Pt, with strong spin-orbit scattering and good interface transparency, is a known pair-breaker; the reference is Nb/Ni, not Nb/Pt, so the suppression cannot be attributed to the Ni exchange field and Pt together, let alone to triplets. Nb/Ni and Nb/Pt/Ni may differ in interdiffusion or dead layers. Nothing in the paper excludes these.

**Standard practice.** A Nb/Pt bilayer, a collinear and a non-collinear state of the same sample, and the suppression's dependence on field angle (P-6, P-7, P-26).

**Strongest reading.** Inserting a Pt layer between Nb(40 nm) and Ni lowers Tc by 0.17-0.39 K compared with Nb/Ni, in a way compatible with, but not specific to, triplet drainage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 (no Nb/Pt or angle-resolved control); C-006
- **Would settle it:** Tc of Nb/Pt bilayers of the same Nb and Pt thicknesses, and of Nb/Pt/Ni with the Ni magnetisation set at different angles to any in-plane SO axis.
- **Summary:** A Tc drop with no Nb/Pt or magnetisation-angle control does not confirm triplets; the cited work ties suppression to non-collinear magnetism.

### C-04: The Rashba field at a flat interface

**Claim (verbatim).** "For a bias current perpendicular to an ideally flat Nb-Pt interface the Rashba Hamiltonian ... becomes zero because the inversion symmetry breaking field E and the electron momentum p become parallel." (pp. 2-3)

**Internal evidence.** A sentence and a sketch (Fig. 2a, b), without a calculation. H_R = α_R (E × p)·σ is a single-electron term; p is the momentum of each quasi-particle (of order the Fermi momentum), not the net momentum associated with the bias current. For E along the interface normal z, E × p = E(−p_y, p_x, 0), which vanishes only for an electron moving exactly along z; electrons with in-plane momentum components, which is nearly all of them in a diffusive, polycrystalline film, feel it. A bias current along z affects only the small drift.

**Literature.** Bergeret and Tokatly [27] (C-002, opened), the cited basis, take a translation-invariant, flat layer with Rashba and Dresselhaus terms Â_z = βσ^z − ασ^y and Â_y = −βσ^y + ασ^z in the transversal geometry (Eqs. 65-66). They assume α and β; they do not derive them from interface geometry, and roughness plays no role. Their component along the stack normal is absent, which agrees with the sentence of the paper taken literally for p along E; the generation condition they give is on α, β and the magnetisation direction (αβ ≠ 0 and h_y ≠ h_z for in-plane magnetisation). Satchell et al. [28] (C-003) restate it for Rashba only, as (2h_x, h_y, h_z) not parallel to h, again with no roughness. The cited sources therefore do not contradict the sentence as written; they treat Rashba coupling of a flat layer as the starting point, which the paper's own reading of the cited conditions (p. 2: SOC at the Nb/Pt interfaces provides the conditions of [25, 27]) also does.

**Alternatives.** A rough interface may change the local direction of E, but that is a change of the SO field's direction distribution, not its creation.

**Standard practice.** A calculation or a measurement of the interfacial SOC (P-7, P-11).

**Strongest reading.** The sentence is true only for an electron moving along E; it does not show that a flat interface lacks Rashba coupling, which the cited theory takes as given; the conditions it sets are on the SOC constants and the exchange field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2-3, Fig. 2(a); C-002
- **Would settle it:** a calculation of the interface SO field for the flat and the rough case, or a measured SO parameter for both sets.
- **Verdict note (Phase 7):** first marked Contradicted on the strength of [27]; lowered, because [27] assumes Rashba coupling of a flat layer without deriving it and does not address the sentence, so no opened source is inconsistent with the claim. The reviewer's own argument (H_R acts on each electron's momentum, not on the net current direction) is physics anyone can check, but it is an argument, not an outside source or the paper's data. Severity stays Major: the paper's stated reason for introducing roughness (Rashba coupling that a flat interface lacks) is not established, and the abstract states it as a purpose (E-03). The paper's own hedge (p. 3, "This can contribute to the enhancement of Rashba spin orbit coupling") shows the conclusion survives only as an untested possibility.
- **Summary:** One line and a sketch, no calculation; H_R acts on each electron's momentum, so a flat interface is not shown to lack Rashba coupling.

### C-05: Canting condition satisfied in the rough devices

**Claim (verbatim).** "A similar condition for the generation of long-range triplet correlations is satisfied in our rough interface devices, because the Ni layer possesses an inplane magnetic moment along with an roughness induced out of plane magnetic component." (p. 5)

**Internal evidence.** Depends wholly on B-02 (no measurement of an out-of-plane component) and C-04.

**Literature.** [28] (C-003) used a deliberately canted [Co/Ni] multilayer with Pt and found no triplet supercurrent. [27] (C-002) applies to a homogeneous exchange field in a proximitised ferromagnet; the devices here are not shown to be proximitised across the barrier.

**Alternatives.** Random local canting produces magnetic inhomogeneity, which makes triplets by a different route, with no need for SOC; the paper does not consider it.

**Strongest reading.** The Ni is in-plane magnetised; any canting is unmeasured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02, C-04
- **Basis:** paper: pp. 3, 5; C-002; C-003
- **Would settle it:** the measurement named under B-02.
- **Summary:** The satisfied condition rests on an out-of-plane moment that was not measured.

### C-06: Experimental proof of triplets at Nb/Pt

**Check.** The statement is imported from [30]-[33]; their records were confirmed (Crossref) but none was opened in this run, so what they report cannot be judged. "Proved" is a strong word for sources of four different kinds (µSR, spin pumping, magnetometry); not assessed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** reading [30]-[33] against the statement.
- **Summary:** Sources [30]-[33] were not opened; the statement cannot be judged.

### C-07: What Satchell et al. attributed their null result to

**Claim (verbatim).** "They attributed this to the micron-sized junctions, which could promote the formation of multiple magnetic domains within the ferromagnetic structure, thereby hindering the generation of triplet correlations." (p. 5)

**Check.** [28] (C-003, opened) reports no equal-spin triplet supercurrent in canted Co/Ni junctions of 6-12 µm diameter and offers two possible causes: "the multi-domain magnetic state of our F layer" and conversion efficiency so poor "that it falls below our experimental detection". The first is reported; the link to junction size is the paper's and the second cause is left out.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** none needed beyond the source.
- **Summary:** The multi-domain explanation is in [28]; the junction-size link and the second explanation are not as stated.

### C-08: Delayed transition as pair drainage

**Claim (verbatim).** "This delayed superconducting transition in the rough interface devices in supplementary Fig S2(a) and (b) could be a signature of the significant drainage of singlet cooper pairs due to triplet formation at the interface, as previously reported[42] by Banerjee et al." (p. 5)

**Internal evidence.** Fig. S2(a), (b): R(2 K) ≈ 0.45 Ω after transitions spread from about 8.3 K to 3-4 K; the smooth devices fall to 0.07 Ω by 6 K and are flat below (S1a, c). That is a difference of several K in the width of the transition.

**Literature.** Banerjee et al. [42] (C-005, opened) report Tc shifts of tens of mK (40-90 mK) with field and magnetisation angle in Nb/Pt/Co/Pt, not broad transitions.

**Alternatives.** Poorer superconducting quality of the Nb grown at the higher pressure (granular, with a 13.9 nm range in Fig. 2c); FIB damage; different track widths. The paper gives Tc and resistivity of neither Nb film.

**Strongest reading.** The rough devices become superconducting over a much wider range and less completely than the smooth ones; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1(a), (c), S2(a), (b); C-005
- **Would settle it:** Tc and RRR of the two Nb films, and the transition of the same devices with the Ni magnetisation varied.
- **Summary:** The hedged drainage reading is not tested; the cited work reports 10-100 mK shifts, not K-wide broadening.

### C-09: A triplet polarisation in the Pt layer

**Claim (verbatim).** "In the superconducting state of the Nb electrodes, a triplet polarization was induced in the Pt layer, which, in the presence of a bias current, can lead to a triplet spin-Hall effect[18]." (p. 2)

**Internal evidence.** No measurement of any spin polarisation in Pt is shown anywhere in the paper; the polarisation is inferred from Fig. 1 (C-03, Unsupported) and Fig. 4. The paper says the devices show no Josephson coupling.

**Literature.** Mal'shukov and Chu [18] (C-001, opened): zero voltage, a stationary supercurrent set by a phase difference, a 2D lateral contact; the authors say the spin-Hall current is absent in that case and that the accumulated spin is non-dissipative. The paper's devices are vertical, finite-resistance and not shown to carry a supercurrent.

**Alternatives.** The effect in the cited theory may exist in a different regime; nothing in the paper shows it in this one.

**Standard practice.** A direct probe of the Pt spin polarisation, or a measurement in the regime of the theory (P-11, P-12).

**Strongest reading.** A premise taken from theory for a different geometry and regime; not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5 (no Josephson coupling established); C-001
- **Would settle it:** a measurement of the Pt spin polarisation (e.g. a spin-sensitive probe) in the superconducting state, or a theory for the vertical, resistive case.
- **Summary:** No spin polarisation of the Pt is measured; the cited theory is for a zero-voltage lateral supercurrent.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-09 (E-01); C-05 (E-03)
- Registry changes made in this phase: none
