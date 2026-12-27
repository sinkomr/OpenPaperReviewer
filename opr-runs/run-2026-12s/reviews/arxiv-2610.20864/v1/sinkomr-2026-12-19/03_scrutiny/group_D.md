# Group D: Mean free paths and the mechanism

### D-01: Electron mean free path of 0.2-0.6 nm

**Check.** Eq. (3) is the free-electron form l = ħ k_F σ/(n e²) with k_F = (3π²n)^(1/3). I recomputed with a = 4.277 Å, four formula units per cell (V = 1.96 × 10⁻²⁹ m³ per formula unit), n = 1, 5 electrons per formula unit and ρ = 152, 177 µΩ cm: l = 0.61, 0.52 nm (n = 1) and 0.21, 0.18 nm (n = 5), i.e. 0.18-0.61 nm; the paper's 0.2-0.6 nm is right. For 0.1 electron per formula unit l = 2.4-2.8 nm, which supports the paper's "a few nanometers" at lower density. The carrier density is assumed, not measured (no Hall data). All values are comparable with or below the lattice parameter (0.43 nm), the regime where the semiclassical mean free path loses meaning (Ioffe-Regel limit; Gunnarsson et al., C-009, abstract). The text elsewhere says "sub-nanometer" and "a few nanometers" (p. 19, p. 21).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputing Eq. (3) for 1-5 electrons per formula unit gives 0.18-0.61 nm, as stated.

### D-02: Grain boundaries are not expected to dominate electron scattering

**Claim (verbatim).** "These values are several orders of magnitude smaller than the measured grain sizes of 9.3-28.8 µm, indicating that electron scattering from grain boundaries is not expected to dominate the room-temperature resistivity in this grain size range." (p. 19)

**Internal evidence.** Mean free path ≈0.2-3 nm over two decades of n (D-01) against 9.3-28.8 µm: ratio ≥ 3 × 10³, i.e. three to four orders of magnitude (the Conclusions say "more than two orders", p. 22, which is also true). The grain-boundary contribution to resistivity scales as l/d: 3 nm/9.3 µm is 3 × 10⁻⁴ of the bulk term (Mayadas-Shatzkes-type scaling, from the first-principles argument, not sourced). The measured ρ is 152-177 µΩ cm, meaning intrinsic scattering is strong. Order-of-magnitude is robust to n.

**Literature.** The comparison with Ref. [26] ("similar to another report", p. 19) could not be checked: Ref. [26] concerns thin films and only its abstract was reachable (C-003).

**Alternatives.** Grain-boundary resistivity could still be a few per cent through boundary chemistry (segregation, carbon films), which a mean-free-path argument does not address; Ref. [10] (C-002) attributes resistivity changes of 14% to excess carbon at boundaries.

**Standard practice.** A mean-free-path comparison is the usual first test (P-26); carrier density is rarely measured in ceramics, and the conclusion holds over the plausible range.

**Strongest reading.** Because the electron mean free path is a few nanometers or less, grain-boundary electron scattering is expected to contribute negligibly for a clean boundary at 9-29 µm; boundary chemistry is not addressed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (3), p. 19; Table 1; C-009
- **Summary:** Mean free path ≲ 3 nm against 9-29 µm grains makes boundary scattering negligible for clean boundaries.

### D-03: Phonon mean free paths are limited by disorder

**Claim (verbatim).** "Similarly, phonon mean free paths in chemically complex, vacancy-containing carbides are expected to be limited by intrinsic disorder and point defect scattering, further supporting the lack of grain size dependence on thermal transport properties observed here." (p. 19)

**Internal evidence.** No estimate or reference is given for phonons. My own estimate, a gray-model l = 3 κph/(Cv v) with κph = 2.5 W/m K, Cv = 268 J/kg K × 10.5 g/cm³ = 2.8 × 10⁶ J/m³ K and v = 4000-6000 m/s (assumed sound speeds; not sourced): l = 0.7-0.4 nm. This supports the claim as plausible, but is mine; real phonon spectra have long-mean-free-path acoustic modes that a gray model ignores, which is why a boundary scattering effect is not excluded by a gray estimate.

**Literature.** None cited. Refs. [17], [18] concern nonmetallic crystals and AlN.

**Alternatives.** Electron-phonon and phonon-phonon scattering also limit phonons; "disorder" is one of several.

**Standard practice.** A stated expectation about phonons needs an estimate (P-26).

**Strongest reading.** Phonon mean free paths are plausibly nanometre-scale (about 0.5 nm by my gray estimate); the paper itself gives no evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 19
- **Would settle it:** A phonon mean-free-path estimate from κph, Cv and sound speed, or a calculation.
- **Summary:** No estimate or source is given; a rough gray-model estimate (0.4-0.7 nm) agrees but is not in the paper.

### D-04: Intrinsic disorder and defect chemistry "may exert stronger influences"

**Claim (verbatim).** "leading to the conclusion that intrinsic disorder and defect chemistry may exert stronger influences on properties" (Abstract)

**Internal evidence.** What is shown: no resolved dependence of κ, D and ρ on grain size (B-05, C-01) and a mean-free-path argument that boundaries cannot dominate (D-02). What is not shown: any measurement of disorder or defect content, any comparison of disorder against grain size on the same footing, or temperature dependence of ρ or κ that would separate residual from phonon scattering. The resistivity of 152-177 µΩ cm with l ≈ 0.2-0.6 nm is itself direct evidence of strong scattering within the grains; compared with 80.9 µΩ cm for (Hf,Ta,Zr,Nb)C (C-012, different composition) it is about twice as high. The between-specimen scatter of ρ (16%) and of κph (30%) exceeds the measurement repeatability and does not follow grain size; the authors cannot separate carbon, oxygen, vacancy and WC effects (p. 20).

**Literature.** Ref. [10] (C-002) shows that excess carbon changes ρ by 14% and κ by 20-30% in this system; Ref. [9] (C-001) shows the series varies in Ta partitioning and lattice parameter (A-05).

**Alternatives.** (1) The null is expected for any bulk transport mechanism: boundary resistance would change κ by less than 1% at R ≤ 10⁻⁸ m² K/W over this range (B-05, my estimate), so the null cannot distinguish disorder from, e.g., electron-phonon scattering or from nothing. (2) The null could hide opposing co-varying effects of Ta homogenisation, Cr/C/O content (A-05). (3) One specimen per condition limits resolution to a few per cent. The paper's hedge ("may") and its p. 20 caveat acknowledge (2) in part.

**Standard practice.** A mechanism claim needs the variable manipulated or measured (P-6, P-7): a series of specimens differing in carbon or oxygen at fixed grain size, ρ(T) or κ(T) to 1000 °C (the authors state these will be addressed separately, p. 4).

**Defence pass (Phase 7).** The claim is a hedge ("may exert stronger influences"), and the paper words the same idea as a possibility throughout: "may instead reflect a stronger contribution from intrinsic disorder/defect scattering" (p. 16), "consistent with a stronger contribution" (p. 17), "may control" (p. 22), and it states that defect chemistry "cannot be independently separated from the influence of grain size" (p. 20). As a possibility the claim is established: the grain-size effect is below a few per cent (B-05, C-01), the specimen-to-specimen resistivity spread (16%) is larger than any grain-size trend, and Ref. [10] (C-002, abstract and p. 11 of the preprint) shows excess carbon changing ρ by about 14% (137 to 120 µΩ cm) in this system. The review's own strongest reading (below) is the same hypothesis. The earlier rating (Partially Supported, Major) treated the abstract as claiming more than "may"; it is lowered to Supported. The stronger sentence on p. 21 is judged under D-05.

**Strongest reading.** Grain boundaries are not the limiting resistance for electrons (and plausibly phonons) at 9-29 µm; strong scattering inside the grains is implied by the resistivity and mean free path; its identification with "intrinsic disorder and defect chemistry" is a hypothesis the data neither test nor contradict, which is how the abstract states it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 16-17, 19-21; Fig. 6; Eq. (3); C-001; C-002
- **Summary:** As a hedged possibility ("may"), stronger influences than grain size are consistent with the data and with Ref. [10].

### D-05: Results "support the hypothesis" that disorder and electron heat transport dominated

**Claim (verbatim).** "These results support the hypothesis that intrinsic disorder/defect scattering and electron heat transport dominated over grain-boundary-controlled effects in this processing window." (p. 21)

**Internal evidence.** This sentence moves from the abstract's "may exert stronger influences" to "dominated". The electron-heat-transport part is supported to the extent of C-02 (58-68%, with unquantified uncertainty). The "dominated over grain-boundary-controlled effects" part is supported by D-02 for electrons, not for phonons (D-03). "Intrinsic disorder/defect scattering ... dominated" is not a measurement: no defect or disorder quantity enters. The authors' p. 20 caveat that defect chemistry "cannot be independently separated from the influence of grain size" is in the paper and sits uneasily with "support the hypothesis ... dominated" two paragraphs later.

**Literature.** As D-04.

**Alternatives.** As D-04.

**Standard practice.** As D-04.

**Defence pass (Phase 7).** The authors can reply that the sentence is worded as a hypothesis ("support the hypothesis"), that the contrast is with "grain-boundary-controlled effects" only, that the next paragraph (p. 22) says "may control", and that p. 20 already states the defect-chemistry limitation and confines the result to "the investigated grain size range". The reply is accepted in part: the verdict stays Partially Supported (the stated narrower form, electrons carry most of the heat and grain boundaries are not limiting, is established; "disorder/defect scattering dominated" is not measured), but a caveat the paper already states, on a conclusion it words as a hypothesis, leaves every conclusion standing: Minor.

**Strongest reading.** Electrons carry the majority of the heat (58-68%, ±10 points) and grain boundaries are not expected to limit electron transport at 9-29 µm; nothing here shows that disorder or defect scattering, rather than other intrinsic mechanisms, dominates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 20-21; Fig. 6b; Eq. (3)
- **Would settle it:** As D-04.
- **Summary:** Electron-dominance and negligible boundary effects are supported; "disorder/defect scattering dominated" is not measured.

### D-06: Smaller grains reduce κ through boundary scattering [15,16]

**Check.** Ref. [16] (abstract, C-004): "grain boundary scattering plays the most important role in bringing down κLat" in half-Heusler alloys, by theory and experiment; Ref. [15] (C-005) concerns insulating materials (predictive model for "the lattice thermal conductivity degradation of insulating materials ... due to the presence of grains"; abstract read in Phase 7). The statement is general and correct for those classes; both concern phonon conduction, not a metal-like carbide with majority electronic conduction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref. [16]'s abstract reports this in a different material class; [15] (abstract only) is a model for insulators.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
- Phase 7: D-04 changed from Partially Supported (Major) to Supported (none); D-05 from Major to Minor; see `07_verification.md`.
