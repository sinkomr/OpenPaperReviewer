# Group D: Mechanism

The reference deep-dives that these verdicts use are in `04_references/` (ref_14, ref_21, ref_07).

### D-01: Position independence and bias immunity rule out drift-limited transport

**Claim (verbatim).** "this response is position-independent and bias-immune, ruling out conventional drift-limited transport" (Abstract)

**Internal evidence.** Two kinds of drift have to be told apart. Drift along the channel under the applied bias is odd in bias; the fast component is not (C-09), so it is not channel photoconduction. That part of the exclusion is shown by Fig. 3. Drift in a built-in field at the contact is a different matter. Such a current does not follow the sign of a bias that drops along the channel: the slow component in Fig. 3f is linear through zero, which says the bias does drop along a resistive channel. A junction photocurrent would then keep its sign and nearly keep its size over ±1 V, exactly as observed. The small step in Fig. 3e between negative and positive bias (about 6%) is of the kind expected if a small part of the applied field reaches the junction. For illustration only: 1 V over a 5 µm channel is 2 kV/cm, against roughly 10 to 30 kV/cm for a 0.1 to 0.3 eV barrier over 100 nm; none of these device numbers is given in the paper. Position independence does not help either, because the scan does not localize the excitation (C-06), and the barrier-free premise is unsupported (A-04, C-03).

**Literature.** Zero-bias photocurrent at metal-MoS2 contacts has been attributed to built-in fields at the junction as well as to thermoelectric effects: "for zero bias Usd = 0 V, we observe a photocurrent response at both contacts", with a component of about 100 ps "most pronounced at the contact regions" that "points towards the presence of electric fields" [C-003]; and the junction model of [C-001] is a Schottky barrier.

**Alternatives.** Junction photovoltaic current in a residual built-in field, ended by recombination or trapping of carriers near the contact. Nothing in the paper excludes it.

**Standard practice.** A test whose outcome differs between a built-in field and a thermal gradient (P-7): gate dependence of the sign, excitation below the gap, or a measured barrier.

**Strongest reading.** The fast component is not photoconduction driven by the applied bias along the channel.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-f; Fig. 2d; p. 6; C-003; C-001
- **Would settle it:** the sign and size of the fast component against gate voltage and for excitation below the band gap, on devices whose contact barrier is measured.
- **Summary:** Bias immunity excludes bias-driven channel photoconduction only; drift in a built-in contact field is also bias-immune and junction-local, and is not excluded.

### D-02: Charge transfer is driven by hot-carrier super-diffusion

**Claim (verbatim).** "These observations—barrier suppression, spatial lifetime invariance, and bias immunity— demonstrate that charge transfer is driven by hot-carrier super-diffusion [14]." (Results, p. 6; also Title, Abstract, Discussion)

**Internal evidence.** The three observations are judged in C-03, C-06 and C-09. Barrier suppression is not shown. Spatial invariance follows for any junction-local response. Bias immunity holds for amplitude and polarity and excludes only channel photoconduction (D-01). Together they establish a fast, zero-bias, junction-local photocurrent whose sign does not follow the bias.

Nothing in the paper observes super-diffusion. Super-diffusion is a statement about transport: carriers spread faster than their equilibrium diffusivity allows. The paper contains no measurement of carrier spreading, diffusivity or transport length, no measurement of carrier temperature, and no dependence on fluence or on excess photon energy, which is what would distinguish hot from cold carriers. The profile in Fig. 2d cannot serve as a transport length, because half of it lies on the opaque electrode (C-06). The paper's own figures name the fast signal differently: "PTE Current" (Fig. 3e), "τPTE" (Fig. 4c), and the titles of Figs. 3 and 4 say "photothermoelectric". A photothermoelectric current driven by a temperature gradient does not require or imply super-diffusive transport; the text uses the two as one.

**Literature.** The sole reference for this sentence, [14], does not exist as cited; the pages given belong to another article [C-020] (`04_references/ref_14.md`). Reference [21], cited with it elsewhere, matches no record; the nearest record reports ballistic propagation "over 150 nm within 20 fs" in perovskite films [C-013]. Transient super-diffusion is a real, published effect: in silicon for "times shorter than 200 ps" [C-014] and in TMDC monolayers "at the initial delay time" [C-015]. Both were established by imaging the spreading of the carriers, the kind of evidence absent here. The paper's own reference for carrier cooling in MoS2 gives "the ∼ 0.6 ps time scale" [C-010], so a hot-carrier state lasting 48 ps needs the phonon argument of group E, which is itself unsupported.

**Alternatives.** (1) Junction photovoltaic current in a built-in field (D-01). (2) A photothermoelectric current from heating of the lattice or of the electrode, as the figure labels suggest and as [C-007] found under steady illumination. (3) A photothermoelectric current from an elevated carrier temperature without anomalous transport. None is excluded by a measurement. Alternative (3) is close to what the authors describe and may be what happens; it is not super-diffusion and is not demonstrated either.

**Standard practice.** A tier-3 mechanism needs evidence aimed at the ordinary explanations (P-11, P-12) and a direct observation of the named effect: imaging of the carrier distribution in space and time.

**Strongest reading.** A fast zero-bias photocurrent is generated at or near the contact and does not follow the bias. The data do not identify its mechanism and contain no observation of super-diffusion in any narrower sense, so no narrower form of the claim stands.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-03, C-06
- **Basis:** paper: p. 6; Fig. 2c-d; Fig. 3e axis label; Fig. 4c legend; no measurement of carrier spreading or temperature anywhere in the paper; C-020; C-013
- **Would settle it:** time- and space-resolved imaging of the photoexcited carriers next to the contact, showing a spreading faster than the equilibrium diffusivity for as long as the photocurrent lasts, together with the dependence of the photocurrent on excess photon energy.
- **Summary:** No measurement of carrier spreading, diffusivity or temperature is reported; the three observations fit a built-in field or a thermoelectric current equally, and the cited reference [14] does not exist.

### D-03: Hot carriers diffuse much faster than cold ones

**Claim (verbatim).** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold) [14, 21]" (Results, p. 6)

**Internal evidence.** Asserted. The paper measures no diffusion coefficient.

**Literature.** Neither cited reference resolves ([14] not found; [21] matches no record, and the nearest record is a perovskite study [C-013]). The general statement is nonetheless supported by work the paper does not cite: a transient diffusivity "up to 1,000 times higher than the room temperature value" in silicon [C-014], and "an equivalent diffusivity of up to 502 cm 2 s −1 at the initial delay time" in monolayer WSe2 against 20.9 cm²s⁻¹ later [C-015].

**Alternatives.** Not applicable.

**Standard practice.** A citation that exists and reports the quantity for the material in question.

**Strongest reading.** Transiently enhanced diffusion of hot carriers has been reported in other experiments, including TMDC monolayers; whether it occurs in these devices, and for how long, is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-014; C-015; C-013
- **Would settle it:** correct references, and a measurement of the diffusivity in these flakes.
- **Summary:** The general statement is supported by published work the paper does not cite; the two references given do not resolve, and nothing is measured in these devices.

### D-04: Carriers driven by an electron-temperature gradient leave before they relax

**Claim (verbatim).** "Driven by the steep electronic thermodynamic gradient (∇Te) at the illuminated interface, these energetic carriers diffuse super-diffusively into the metal contact prior to energy relaxation, enabling multi-GHz bandwidths in low-mobility TMDCs [14]." (Results, p. 6)

**Internal evidence.** Asserted; Fig. 2a is a schematic. No carrier temperature or gradient is measured, and no dependence on fluence or photon energy is shown. A prompt extraction recorded with the stated sub-picosecond resolution should rise within about a picosecond; the traces rise over 6 to 9 ps (A-03), so either the resolution is several picoseconds or the current builds up slowly. The 48.5 ps duration is no objection in itself: the paper has extraction continue for as long as carriers stay hot (p. 9), which fits "prior to complete energy dissipation" (p. 2).

**Literature.** [14] does not exist as cited. Cooling in few-layer MoS2 takes about 0.6 ps [C-010].

**Alternatives.** As D-02.

**Standard practice.** As D-02 (P-7, P-11, P-12).

**Strongest reading.** A hypothesis about the origin of the fast current, compatible with the data and not tested by them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 6; Fig. 1b; Fig. 2a; C-010
- **Would settle it:** as D-02, plus the carrier temperature against time near the contact.
- **Summary:** The electron-temperature gradient and extraction before relaxation are asserted, not measured; a prompt extraction also fits poorly with a 6 to 9 ps rise at the stated sub-picosecond resolution.

### D-05: Pump-probe work has shown super-diffusive transport within TMDCs

**Claim (verbatim).** "ultrafast optical pump-probe spectroscopy has revealed non-equilibrium hot-carrier energy relaxation and super-diffusive transport within TMDCs [13,14]" (Introduction, p. 2)

**Internal evidence.** A statement of prior work.

**Literature.** [13] exists and concerns a different material: "hot-carrier migration in methylammonium lead iodide (CH3NH3PbI3) thin films" [C-025]. [14] does not exist as cited. The statement itself is true of work the paper does not cite: transient super-diffusion in monolayer WSe2, MoWSe2 and MoSe2 [C-015], and hot-carrier relaxation in few-layer MoS2 [C-010].

**Alternatives.** Not applicable.

**Standard practice.** References that report what they are cited for.

**Strongest reading.** The statement holds for the literature; the two references given for it do not show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-025; C-015; C-010
- **Would settle it:** replacing [13] and [14] with references on TMDCs.
- **Summary:** True of the literature, but [13] is a perovskite study and [14] does not exist as cited.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (E-04, F-05)
- Registry changes made in this phase: none
