# Phase 3: Group E

### E-01: κ does not satisfy Wiedemann–Franz

**Claim (verbatim).** "The results show that the thermal conductivity does not satisfy the Wiedemann-Franz law." (Abstract)

**Internal evidence.** Apparent κ exceeds LT/ρ by 4.6 at 293.5 K and about 30–60 below 135 K. Wiedemann–Franz relates the electronic part to σ; a total above LT/ρ shows an added channel (or an error), not a failure of the law. The ρ is from a different sample, in plane; κ is cross plane.

**Literature.** [19] finds the law holds for disordered electrons including interaction corrections, at low temperature [C-006]. ρ is above other reports [C-002].

**Alternatives.** (i) ρ too high by the reduction: at 200 µΩ·cm κe(295 K) = 3.6 W/mK and the excess at room temperature nearly vanishes, though about 13× remains at 90 K if the peak were real. (ii) Interface terms: matching κe at 295 K would need the reference interface to exceed the two film interfaces by about 8×10⁻⁸ m²K/W, possible only at the top of the typical range [C-003]. (iii) Frequency artefacts (C-04), a 1.6-fold effect.

**Standard practice.** P-6, P-19: the alternatives are not tested.

**Authors’ best reply.** The models in question set the total κ to LT/ρ (Introduction), and the measured total is 4.6 times that or more. This supports the narrower statement, as far as ρ and the extraction hold.

**Strongest reading.** With the paper's ρ, the apparent cross-plane κ is well above LT/ρ; on balance a real excess is likely at room temperature if ρ is right, which is not verified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3; C-002, C-003
- **Would settle it:** ρ and κ on the same film and chip, with a thickness series.
- **Summary:** Apparent total κ exceeds LT/ρ; that is not a breach of the law, and depends on an unusual ρ.

### E-02: Phonon-dominated transport in MoSi

**Claim (verbatim).** "thermal transport in MoSi is not dominated by electrons but by phonon-like excitations" (Abstract; title; Sec. V)

**Internal evidence.** Rests on κ − LT/ρ. At 295 K the paper's numbers give a non-electronic share of 78 %. But the paper's own T³ fit, extrapolated well below its 55–75 K range, gives a lattice κ equal to LT/ρ at T = (2.44×10⁻⁸ / (8×10⁻⁶ × 2.8×10⁻⁵))^½ = 10 K, and at Tc = 7.2 K 0.010 against 0.022 W/mK. The title and abstract give no temperature limit.

**Literature.** Amorphous-solid lattice conductivity above the plateau is of the minimum-conductivity kind [C-008]; values of minimum lattice κ for crystals span about 0.1–2.6 W/mK [C-011]. An estimate l = 3κ/(Cv) with assumed C = 2×10⁶ J/m³K and v = 4 km/s gives 6 nm at 16 W/mK, long for a glass.

**Alternatives.** High ρ (B-05), interfaces (C-02), artefacts (C-04).

**Standard practice.** P-6, P-8 depart.

**Strongest reading.** In the cross-plane direction of this film, between about 100 and 300 K, a non-electronic channel would carry most of the apparent heat flow if ρ and the extraction are right. Nothing is shown for in-plane transport, few-nm films or device temperatures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3 and caption; C-008
- **Would settle it:** Separation of electronic and lattice terms on one film, extended below 20 K.
- **Summary:** Holds at most for this film above about 50 K; the paper’s own fit, extrapolated, puts electrons first below 10 K.

### E-03: Wiedemann–Franz-only electrothermal models are incomplete

**Claim (verbatim).** "Electrothermal models that rely solely on the Wiedemann-Franz law to simulate thermal transport in MoSi assume that heat transport is dominated by electron transport and are thus incomplete." (Sec. V, p. 4; abstract)

**Internal evidence.** Data are cross-plane, 91 nm, 54–294 K. SNSPD and RSFQ modelling concerns lateral transport in films of a few nm near or below Tc. Extrapolating the paper's T³ fit (E-02), lattice κ is below LT/ρ at those temperatures; the extrapolation is not a measurement.

**Literature.** [7] and [8] were reached as abstracts only [C-004, C-005].

**Alternatives.** Models may already treat phonons separately through substrate coupling terms; not checked.

**Standard practice.** P-8: the conclusion outruns the measured range.

**Strongest reading.** A model of 91 nm MoSi above 50 K that used only LT/ρ cross-plane would, if the data hold, underestimate conduction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3; Sec. V
- **Would settle it:** κ near 1–10 K, or in-plane data on a device-thickness film.
- **Summary:** No support at device temperatures or thicknesses; the paper’s own fit, extrapolated, points the other way there.

### E-04: Relation to weak localization

**Claim (verbatim).** "We argue that this property might be related to the weak localization visible in the resistivity as a function of temperature curves of the superconductor." (Abstract)

**Internal evidence.** The argument is that strong scattering shortens the electron mean free path, raising ρ and lowering κe, while phonons are not equally affected. Fig. 1 shows a high ρ with negative slope. No second sample with different disorder is measured.

**Literature.** [12] attributes the negative slope to weak localization at short mean free path [C-001]; it says nothing about phonons or thermal transport. [22] was reached as an abstract only [C-012].

**Alternatives.** Amorphous structure also shortens phonon mean free paths [C-008], so the premise that only electrons are affected does not follow.

**Standard practice.** P-6: no comparison across disorder.

**Strongest reading.** A large resistivity makes the electronic estimate small, so any lattice part is relatively large. A role of weak localization as such is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-001, C-008
- **Would settle it:** κ and ρ for films of differing disorder, for example annealed or of different composition.
- **Summary:** High ρ lowers κe; nothing tests a link with weak localization itself.

### E-05: Weak localization from strong electron–electron scattering

**Claim (verbatim).** "It is possible to show that weak localization effects in MoSi can be explained by strong electron-electron scattering with a corresponding short scattering length" (Sec. IV, p. 4)

**Internal evidence.** The paper offers no analysis of MoSi; it cites [12].

**Literature.** [12] does not mention MoSi. It explains the Mooij rule by weak localization from static disorder limited by electron–phonon dephasing, and states that the direct contribution of electron–electron scattering can be neglected in its range [C-001].

**Alternatives.** Electron–electron interaction corrections (Altshuler–Aronov) are a separate quantum correction. [12] says it is larger than the weak-localization one in three dimensions and often seen in high-resistivity alloys, so a sentence naming that correction, not weak localization, would be tenable.

**Standard practice.** Not applicable.

**Strongest reading.** Strong disorder gives a short electron mean free path and weak-localization corrections.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** A magnetoresistance analysis giving the dephasing mechanism in this film.
- **Summary:** The cited work names static disorder and phonons, and sets electron–electron scattering aside.

### E-06: Makinson on ideal alloys

**Check.** Only the abstract of [22] was reached; it concerns separating electronic and lattice conductivity and does not contain the sentence [C-012]. The full text may.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-012
- **Would settle it:** The passage in Makinson 1938.
- **Summary:** Full text not reached.

### E-07: Nothing else shortens the phonon mean free path

**Claim (verbatim).** "We are not aware of additional effects that would significantly reduce the phononic scattering length, and hence interpret our results in terms of phonon-dominated thermal conductivity." (Sec. IV, p. 4)

**Internal evidence.** No estimate of the phonon mean free path is made, and the paper calls the film amorphous.

**Literature.** Structural disorder is what holds κ of amorphous solids near the minimum value [C-008, C-009].

**Alternatives.** Disorder, interfaces and film boundaries each limit phonons.

**Standard practice.** P-18 departs.

**Authors’ best reply.** “Additional” may mean beyond the structural disorder already present, and phonons could still carry most of the heat with a short path. The sentence gives no estimate either way (Sec. IV), and the benchmarks are for insulators, so the premise is unshown rather than disproved.

**Strongest reading.** Phonons need not scatter as electrons do; that they are little affected by disorder here is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. II, IV; C-008, C-009
- **Would settle it:** A mean-free-path estimate from measured heat capacity and sound velocity.
- **Summary:** No estimate is given, and amorphous structure is itself a known strong limit on phonons.

### E-08: Other disordered SNSPD materials may behave alike

**Check.** A hedged extrapolation from one film with no second material measured. It is too vague to test as written without a predicted size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** κ and ρ of NbTiN, NbN or WSi films.
- **Summary:** No data on other materials.

### E-09: Direct measurements are needed

**Check.** A recommendation; the argument that κ should not be inferred from ρ without test is sound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reasonable recommendation.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
