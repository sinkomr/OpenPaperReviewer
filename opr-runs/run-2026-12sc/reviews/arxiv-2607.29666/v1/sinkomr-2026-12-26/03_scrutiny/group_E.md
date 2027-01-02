# Phase 3: Group E, Significance and conclusions

### E-01: Novelty

**Claim (verbatim).** "Release-free phononic crystals have emerged as a way to address this challenge – but had yet to be shown compatible with strong electromechanical interactions" (Abstract; VI)

**Internal evidence.** The paper's 'To our knowledge this is the first release-free crystal device to reach this regime' says the same.

**Literature.** [46] (C-010) reports g/2π = 0.36 MHz and says it approaches strong coupling. Moores et al. (C-011) reached strong coupling with a surface-wave cavity between Bragg mirrors, which is release-free but not a wavelength-scale crystal cavity; it is not cited.

**Alternatives.** A search can miss work.

**Standard practice.** P-11.

**Strongest reading.** True for phononic-crystal defect cavities, as far as two web searches and the paper's references show.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010; C-011
- **Summary:** No earlier release-free wavelength-scale crystal cavity with strong coupling was found; release-free SAW Bragg cavities did reach it.

### E-02: Transfer to sapphire

**Claim (verbatim).** "The silicon-optimized geometry transfers to sapphire with comparable coupling and quality factors" (Sec. VII)

**Internal evidence.** Room-temperature Qi 384 and 387; cryogenic 1e4 each. γc 39 against 96 kHz. Table II has '-' for LiSa gem.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-13.

**Strongest reading.** Comparable Qi, and feedline coupling at least as large on sapphire.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; paper: Table II
- **Would settle it:** A sapphire device with a resonator.
- **Summary:** Q is comparable and γc is higher on sapphire; no electromechanical gem was measured on sapphire.

### E-03: Sweep shows well-confined modes and state transfer

**Claim (verbatim).** "a wide sweep of defect geometries consistently yields a well-confined mode – so release-free phononic crystals remain compatible with state-transfer operations between microwave photons and phonons" (Sec. VII)

**Internal evidence.** Room-temperature Qi of 200 to 500 is material limited by the paper's own argument, so it bounds radiation Qi only from below, at a few hundred. Some geometries did not work. Compatibility with state transfer needs g well above κ and γ, shown for one device.

**Literature.** None.

**Alternatives.** A mode with radiation Qi of 1e3 would look the same at room temperature.

**Standard practice.** P-13, P-19.

**Strongest reading.** The sweep consistently gives a measurable resonance. Compatibility with state transfer stands on the coupled device (Fig. 5, g well above κ and γ), not on the sweep.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; paper: Fig. 3d,e; paper: Sec. VI, Fig. 5
- **Would settle it:** Cryogenic Qi across the sweep.
- **Summary:** The room-temperature sweep cannot show confinement; compatibility with state transfer stands on the one strongly coupled device.

### E-04: Compact scalable interfaces

**Claim (verbatim).** "Our results establish release-free phononic crystals as compact, scalable interfaces between microwaves and gigahertz sound" (Abstract)

**Internal evidence.** The footprint and strong coupling are shown. One coupled device; standalone yield is not counted; non-working devices appear hatched in Fig. 3; App. C reports offsets to 3 µm and App. J fractures. The coupled device's Qm = 1200, six to eight times below the standalone 7e3 to 1e4.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-13, P-19.

**Strongest reading.** A compact release-free interface with strong coupling is demonstrated in one device; scalability is a prospect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: App. C; paper: App. J
- **Would settle it:** Several coupled devices with yield and spread of g, κ, γ.
- **Summary:** Compact is shown; scalability rests on one coupled device, an undiscussed Qm of 1200 and transfer printing with fractures and offsets.

### E-05: Imperfections, not design

**Claim (verbatim).** "The present devices are limited by imperfections rather than design" (Sec. VII)

**Internal evidence.** The text: internal Q 1e4 'where the weak power dependence points to radiation loss', simulations higher, so 'most likely fabrication disorder'. No disorder simulation or measurement is given. App. G says 'radiation- and metal-loss-limited'.

**Literature.** [27] (C-002): electrode placement, a design choice, set Qi there, though its on-defect devices still reached about 1.4e5 at 2 GHz.

**Alternatives.** Aluminium on every cell is part of the design.

**Standard practice.** P-7, P-24.

**Strongest reading.** Ideal-geometry radiation loss is not the limit; what is, is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Sec. V, VII; C-002
- **Would settle it:** The controls under C-09.
- **Summary:** Follows from C-09 and simulated ideal radiation Q; material and electrode loss of the design itself are not excluded.

### E-06: Literature table rows

**Claim (verbatim).** "LNOS EMC (This work) NS-PC 4.7 72.6 kHz 30 MHz 10^4 7.0 × 10^3 2026" (App. G, Table II)

**Internal evidence.** 72.6 kHz is the room-temperature maximum over the sweep; Qi = 1e4 is the 4.94 GHz device of Fig. 4b; gem = 30 MHz is the coupled device at 5.20 GHz. The LiSa row likewise pairs a room-temperature 198 kHz with the 5.57 GHz cryogenic Qi and lists 5.2 GHz.

**Literature.** None.

**Alternatives.** The caption calls the entries 'representative', and '4.7 GHz' could be a room-temperature or nominal value; each number may be read as a value obtained on the device type.

**Standard practice.** P-15.

**Strongest reading.** Best values obtained on the platform, not one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; paper: Fig. 4b; paper: Table I
- **Would settle it:** Mark the rows as composite or give one device per row.
- **Summary:** The values hold as platform figures, not for one device: room-temperature maximum γc, cryogenic Qi from a 4.94 GHz device, gem from a 5.2 GHz one.

### E-07: Room-temperature critical coupling at lower frequency

**Claim (verbatim).** "larger devices with higher IDT capacitance and the favorable low-frequency losses of aluminum and lithium niobate [30, 35] open a route to critical coupling at room temperature" (Sec. VII)

**Internal evidence.** No calculation is given.

**Literature.** [30] (C-007) supports higher Q at lower frequency for LN SAW devices; it does not address these devices.

**Alternatives.** Larger devices add modes and clamping loss.

**Standard practice.** P-13.

**Strongest reading.** A plausible direction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VII
- **Would settle it:** An estimate of γc(f) and γi(f).
- **Summary:** An outlook with no estimate of γc against γi at any lower frequency.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
