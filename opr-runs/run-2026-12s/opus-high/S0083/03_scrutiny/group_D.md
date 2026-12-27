# Group D: Hot-carrier super-diffusion

### D-01: Hot-carrier super-diffusion is the operative mechanism

**Claim (verbatim).** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism" (Abstract, sentence 4)

**Internal evidence.** The paper measures no quantity specific to this mechanism: no carrier temperature, no diffusion coefficient, no spatial spreading of carriers, no dependence on the temperature gradient (fluence, spot size, lattice temperature). The identification is by elimination, and the eliminations do not hold. The contacts are not shown to be barrier-free (A-01, A-02, C-03). The position scan samples the edge through the spot tail and does not vary the transport distance (C-05). Bias immunity excludes only photoconductive drift in the applied field (C-08). A GHz response does not require hot carriers (B-05). The mechanism would itself predict what is not seen: with the paper's Dhot ≈ 10 Dcold ≈ 26 cm² s⁻¹, carriers generated 4 µm from the edge would need ≈ 3 ns to reach it (C-05), so the lifetime should grow with distance; it does not (Fig. 2c inset). The paper also notes that hot carriers "rapidly cool within hundreds of femtoseconds" (p. 8–9), yet the mechanism needs them to stay hot for 14–70 ps, i.e. about 20–120 times longer than the ≈ 0.6 ps cooling time of C-006 (14.2/0.6 ≈ 24; 70/0.6 ≈ 117); this rests on the phonon-bottleneck argument (group E), which is not established either.

**Literature.** The two references cited for super-diffusion, [14] and [21], could not be found as cited (C-012, C-013). Nie et al. (C-006, abstract) find that in few-layer MoS2 cooling of the hot carrier distribution "occurs on the ∼ 0.6 ps time scale via carrier-phonon scattering", with hot phonons involved. Najafi et al. (C-015) observed transient super-diffusion in silicon, by imaging the carrier cloud; this is the kind of direct evidence absent here. In TMDCs, pump-probe microscopy has imaged transient super-diffusion of energetic carriers, but only at early times: diffusivities up to 502–2295 cm² s⁻¹ "at the initial delay time" in monolayer WSe2, MoWSe2 and MoSe2 (C-019, abstract), and in suspended MoSe2 a fast regime of "diffusivities up to 1000 cm2/s" followed "After ~1.5 ps" by negative diffusion and trap-limited exciton transport (C-020, abstract). The phenomenon is therefore known in TMDCs, but on a ≲ 1.5 ps scale, not the 14–70 ps the mechanism here requires. (Added in Phase 7.)

**Alternatives.** (a) Photothermoelectric current from a thermalized electron or lattice temperature gradient at the contact (a conventional mechanism: the paper itself labels the fast component "PTE" in Figs. 3–4); (b) photovoltaic current from a residual contact field, with recombination-limited decay (C-003); (c) device RC (A-04). None is excluded by a measurement. (a) is the most economical reading of Figs. 3–4.

**Standard practice.** For a tier-3 mechanism, a measurement that differs between it and (a)–(c) (P-8, P-12, P-13): spatially resolved carrier spreading (as in C-015), carrier-temperature dynamics, fluence and lattice-temperature dependence, gate dependence of sign (Seebeck sign change vs PV).

**Strongest reading.** A zero-bias, fast (tens of ps) photocurrent component localized at the MoS2/Au edge, whose amplitude is insensitive to applied bias; consistent with a thermoelectric or a contact-field origin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Depends on:** C-03, C-05, C-07, C-08, D-02
- **Basis:** paper: Fig. 2c inset; Fig. 2d; Fig. 3e; Results p. 6–9 (no measurement of D or Te); C-006; C-012; C-013; C-020
- **Would settle it:** A direct measurement of carrier spreading or carrier temperature at tens of ps (e.g. spatiotemporal pump-probe microscopy), with fluence and gate dependence of the photocurrent.
- **Summary:** No measurement specific to super-diffusion; eliminations fail and the mechanism would predict distance dependence not seen.

### D-02: Hot carriers have D an order of magnitude above cold carriers

**Claim (verbatim).** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold) [14, 21]" (Results, p. 6–7)

**Internal evidence.** Not measured in the paper. The paper limits the statement to the hot phase: "Before dissipating their excess energy into the crystal lattice, these hot carriers possess…" (p. 6).

**Literature.** [14] and [21] could not be found at the cited volumes and pages or by title (C-012, C-013); the closest record to [21] by first author, volume and page is a Nature Physics paper on perovskite films (C-016, record only). The statement itself is supported for other TMDCs at early times (found in Phase 7): Zhou et al. (C-019, abstract) report an "equivalent diffusivity of up to 502 cm 2 s −1 at the initial delay time, followed by a slow linear diffusive regime (20.9 cm 2 s −1) in the monolayer WSe 2" (a factor ≈ 24), and up to 2295 cm² s⁻¹ in monolayer MoSe2; Lo Gerfo Morganti et al. (C-020, abstract) report "diffusivities up to 1000 cm2/s" for non-thermalized and quasi-thermalized carriers in suspended MoSe2, ending after ≈ 1.5 ps. Najafi et al. (C-015) report the same behaviour in silicon. No MoS2 value was found, and none for the 5–30 nm flakes studied here.

**Alternatives.** Not applicable.

**Standard practice.** A measured or properly sourced value for the material and regime (P-12).

**Strongest reading.** Energetic carriers in TMDCs have transient diffusivities one to two orders of magnitude above the cold value, for about the first 1.5 ps, as shown in monolayer WSe2 and MoSe2 and in suspended MoSe2; not shown for MoS2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 6–7; C-012; C-013; C-015; C-019; C-020
- **Would settle it:** Correct references for [14] and [21] (e.g. C-019, C-020), or a measurement of D in these flakes.
- **Summary:** Transient Dhot ≫ Dcold is reported in other TMDCs for ≲1.5 ps (C-019, C-020); the cited sources could not be found.

### D-03: ∇Te drives super-diffusive transport into the contact, enabling GHz bandwidth

**Claim (verbatim).** "Driven by the steep electronic thermodynamic gradient (∇Te) at the illuminated interface, these energetic carriers diffuse super-diffusively into the metal contact prior to energy relaxation, enabling multi-GHz bandwidths in low-mobility TMDCs [14]." (Results, p. 7)

**Internal evidence.** Asserted with the schematic of Fig. 2a. ∇Te is not measured or estimated. Same evidence as D-01.

**Literature.** [14] could not be found (C-012).

**Alternatives.** As for D-01.

**Standard practice.** As for D-01.

**Strongest reading.** A possible picture, consistent with but not required by the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** D-02
- **Basis:** paper: Fig. 2a; Results p. 7; C-012
- **Would settle it:** As for D-01.
- **Summary:** The mechanism is drawn, not measured; its cited source could not be found.

### D-04: Barrier suppression, position invariance and bias immunity demonstrate super-diffusion

**Claim (verbatim).** "These observations—barrier suppression, spatial lifetime invariance, and bias immunity— demonstrate that charge transfer is driven by hot-carrier super-diffusion [14]." (Results, p. 6)

**Internal evidence.** "Barrier suppression" is not observed (A-01, A-02); position invariance does not test transit (C-05); bias immunity excludes only applied-field drift (C-07, C-08). None of the three observations is specific to super-diffusion: each is also expected for a conventional photothermoelectric current at the contact (D-01, alternative a).

**Literature.** C-012 (not found).

**Alternatives.** As for D-01.

**Standard practice.** P-8.

**Strongest reading.** The three observations are consistent with a local, non-photoconductive current at the contact edge.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-03, C-05, C-07
- **Basis:** paper: Figs. 2–3; Results p. 6; C-012
- **Would settle it:** An observation that differs between super-diffusion and a conventional thermoelectric current (e.g. lifetime vs spot–edge distance beyond the spot tail).
- **Summary:** None of the three observations is specific to super-diffusion; one is not observed at all.

### D-05: Super-diffusion lasts as long as carriers stay hot

**Check.** The statement is close to a definition of hot-carrier super-diffusion. The cited [14] and [21] could not be found (C-012, C-013), but Najafi et al. (C-015) state the same relation for silicon, and in suspended MoSe2 the fast regimes are those of "high-energy non-thermalized and quasi-thermalized carriers" (C-020, abstract): "We attribute the transient super-diffusive behaviour to the rapid expansion of the excited carrier gas, which equilibrates with the environment in 100 150 ps."

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Near-definitional; supported by Najafi et al. for silicon although the cited sources could not be found.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
- Phase 7: D-02 changed from Unsupported (Major) to Partially Supported (Minor) after sources C-019 and C-020 were found; D-01 and D-05 literature extended (see 07_verification.md).
