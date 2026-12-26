# Group F: Premises, comparison and significance

### F-01: Epitaxy between the two YIG layers is often disrupted by lattice-mismatched AFI spacers

**Check.** The NiO junctions of [8] (full text of the preprint opened, C-002): "The B-YIG grows along [111] direction of the substrate while the T-YIG does not, probably because the polycrystalline NiO spacer broke epitaxial relation". The statement holds for the NiO case; [9] was not opened (record only, C-019) and the abstract of [10] (YIG/CoO/YIG, read in Phase 7, C-020) says nothing on epitaxy, and "often" is a loose quantifier for two or three spacer materials.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-019; C-020
- **Summary:** [8] reports a polycrystalline NiO spacer breaking epitaxy of the top YIG.

### F-02: Degraded top-YIG quality limits magnon transmission

**Claim (verbatim).** "it simultaneously degrades the crystalline quality of the top YIG layer, thereby limiting the magnontransmission efficiency." (Abstract)

**Internal evidence.** Asserted; of the cited [20]-[22], [21] and [22] concern annealing and damping of YIG films (titles; the abstract of [22] was read in Phase 7, C-018) and [20] concerns magnon-mediated current drag (title only, C-016, C-017 for [21], unverified), so none of them concerns junction transmission by its title or abstract. [8] states that "both" YIG layers are single-crystalline with different orientations (C-002), and attributes the larger signal of the bottom layer to its better quality; in [8]'s Eq. (1), the top layer's quality enters through the decay ratio a_YIG of the bottom layer's current in the top layer, so a lower top-layer quality can lower the transmitted contribution. Whether this limits the ratio in the earlier junctions is not shown; a worse top layer would also lower J_T and raise the ratio η = aJ_B/J_T (E-02). The paper's own MJR (≤ 43%) is not larger than the NiO junctions' values (F-05), which does not support the claim.

**Strongest reading.** A lower-quality top layer is expected to attenuate the bottom layer's current more; there is no measurement showing that this limited the transmission in earlier junctions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 4; C-002; C-016; C-017; C-018
- **Would settle it:** Damping and SSE transmission for NiO-spacer junctions with top layers of different quality.
- **Summary:** The inference from top-layer quality to transmission is asserted; the supporting references concern single films.

### F-03: Earlier AP states came from coercivity differences due to spacer-induced quality variation

**Claim (verbatim).** "the antiparallel (AP) magnetic configuration between the top and bottom YIG layers was realized by exploiting differences in coercivity arising from variations in crystalline quality induced by the lattice-mismatched spacer.[17–19]"

**Check.** [8] (opened): "Epitaxial growth and larger thickness endow the bottom YIG with lower coercivity (HC) and larger magnetization than the top YIG on the NiO spacer", with Hc ≈ 3 Oe for the bottom and ≈ 16 Oe for the top layer (C-002); the authors of [8] name two causes, epitaxy and thickness (100 against 60 nm). So the NiO case is supported by [8], which the paper cites elsewhere. The sources cited at this sentence, [17]-[19], are works on polycrystalline YIG ceramics: the abstract of [17] (opened, C-004) is on sintering, grain growth and microstructure-dependent properties including coercive force; [18] and [19] have the titles "Dependence of developing magnetic hysteresis characteristics on stages of evolving microstructure in polycrystalline yttrium iron garnet" and "Dependence of Magnetic Hysteresis on Evolving Single-Sample Sintering in Fine-Grained Yttrium Iron Garnet" (records only, C-005, C-006). None concerns magnon valves or junctions, and "most of the previously reported magnon valves and magnon junctions" is not documented (e.g. YIG/Au/YIG [5], whose abstract was opened in Phase 7 [C-011], has a metal spacer and no lattice-mismatched oxide).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-004; C-005; C-006; paper: pp. 3-4
- **Would settle it:** Citing the valve and junction papers themselves for the origin of the coercivity differences.
- **Summary:** [8] supports it for NiO junctions; the cited [17]-[19] concern polycrystalline ceramics.

### F-04: GGG/YIG lattice mismatch of 0.057%

**Check.** With the commonly quoted cubic lattice parameters a(YIG) = 12.376 Å and a(GGG) = 12.383 Å, (12.383 − 12.376)/12.376 = 5.7e-4 = 0.057%, equal to the stated value (calculation; the two lattice parameters are values recalled by the author of the review). The abstracts of [23] and [24] (opened, C-008, C-009) report epitaxial YIG on GGG but give no lattice parameters. In Phase 7 the full text of [28] (Hauser et al., Sci. Rep. 6, 20827, opened, C-010) was read: it states "the small lattice mismatch of YIG on GGG which is only 0.057%", the same number, from a source other than the two the paper cites. The recalled lattice parameters themselves remain unverified (C-011).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-010; C-011
- **Summary:** 0.057% follows from the standard lattice parameters and is stated in the full text of [28]; the abstracts of the cited [23], [24] give no value.

### F-05: Superior crystalline quality, thereby reducing magnon current loss, compared with NiO junctions

**Claim (verbatim).** "Compared with previously reported magnon junctions employing non-epitaxial spacers such as NiO, this structure preserves superior crystalline quality, thereby reducing magnon current loss." (Conclusion, p. 16)

**Internal evidence.** The first half rests on Fig. 3 and the limits found in C-07 and C-06 (single films; damping only). The second half, "reducing magnon current loss", has no measurement: no magnon decay length or transmission in the GGG/Pt-NP spacer is determined, no junction with NiO is built here, and η is not compared with earlier junctions. The paper does not mention that in [8] the AP-state signal is cancelled to zero at a critical temperature in the NiO junctions of its Fig. 6c ("The most interesting case is η_mv = 0 where the net magnon current at the YIG/Pt interface becomes zero", C-002); by the present paper's own definition that corresponds to η = 100%, higher than the 43% reported here, at the cost of a different top-layer quality. The comparison is therefore not made and what can be read from [8] gives no sign of a lower loss here. Because η = aJ_B/J_T, a larger J_T from a better top layer would lower η at given transmission (E-02).

**Literature.** [8] [C-002]: decay length in NiO 3.5-4.5 nm between 100 and 200 K.

**Alternatives.** The loss through GGG 5-7 nm may be comparable to or greater than through NiO 4-8 nm; Zhu et al. [25] give up to 7 nm in GGG [C-003] (abstract).

**Strongest reading.** A YIG film on the GGG/Pt-particle spacer shows a lower Gilbert damping than a YIG film on NiO (C-04); whether the junction loses less magnon current than a NiO junction is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: p. 9, p. 16, Fig. 6b; C-002; C-003
- **Would settle it:** A NiO-spacer junction and a GGG/Pt-NP junction made and measured in the same way, comparing η and the signal magnitude, plus the decay of the transmitted signal with spacer thickness.
- **Summary:** Lower damping of a single film is shown; reduced magnon loss in the junction is not measured or compared with NiO junctions.

### F-06: Near-100% MJR is predicted for FI/AFI/FI junctions

**Check.** [16] (full text opened, C-001): the abstract reports that "we numerically simulate the magnon junction effect using the Green's function formalism, and result shows near 100 % magnon junction ratio", for a FMI/AFMI/FMI junction with parameters given on p. 5 of the preprint (20 sites per layer, α = 0.01 for FMI and 0.001 for AFMI), and MJR = (J↑↑ − J↑↓)/(J↑↑ + J↑↓) with J↑↓ = 4.79e-7 eV against J↑↑ = 6.53e-4 eV. The abstract's wording of the paper's claim matches, with the qualifier "high-quality".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** [16] simulates an FMI/AFMI/FMI junction with a near-100% MJR.

### F-07: The design will shed light on low-loss magnon junctions with high MJR

**Claim (verbatim).** "Hopefully, this YIG/GGG/Pt-nanoparticles/YIG design will shed light on the realization of low-loss magnon junctions with high MJR" (p. 4)

**Check.** A hope; too vague to test. It would become testable as: "a junction with this spacer type reaches η above X% (with an uncertainty) at 300 K, or a transmission loss lower than that of NiO junctions measured on the same footing". The data give η ≈ 21-29% at 300 K and 43% at 225 K (E-01).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** A stated target for η and for the loss, measured against a NiO reference junction.
- **Summary:** An expression of hope; no testable statement.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
