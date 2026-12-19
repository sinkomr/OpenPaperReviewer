# Group F: Interface and architecture

### F-01: No separate gate insulator is needed

**Check.** The gates are metal electrodes on the substrate surface (Fig. 1a-b) and the STO substrate is the dielectric between gate and channel; no gate insulator is deposited. This is a statement about the design, and it holds. Whether the design is advantageous is in F-02 to F-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The device has lateral metal gates on bare STO and no deposited gate dielectric.

### F-02: Interface disorder is reduced

**Claim (verbatim).** "reducing interface disorder" (Abstract 5)

**Internal evidence.** Asserted. No measurement of interface disorder (trap density, hysteresis, low-frequency noise, mobility against a reference substrate) is given. The HMDS layer between STO and MoS2 is not characterised. The mobility discussion (p. 11) attributes the low-temperature behaviour to "charged impurities present due to defects". The room-temperature SS of 641 mV/dec corresponds to a factor 1 + (Cs + Cit)/Cg of 10.8, which leaves room for a large trap contribution; it does not show a small one. The only comparison substrate (SiO2, SI-2) differs in geometry.

**Literature.** HMDS reduces traps on SiO2 by a silanol mechanism (C-017); transferred STO dielectrics reach 66 mV/dec (C-004), showing that the STO interface can be good, but not that this one is.

**Alternatives.** The interface may be as disordered as on SiO2; the measurements cannot tell.

**Standard practice.** An interface claim is supported by trap density or hysteresis and noise compared with a reference (P-6, P-12).

**Strongest reading.** The narrower statement established is that no deposited gate dielectric lies between the gates and the channel (F-01); any reduction of interface disorder is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 4, p. 11, Fig. 2c, Fig. 3d; C-017
- **Would settle it:** hysteresis, trap density (from SS or C-V) and low-frequency noise for matched flakes on STO and SiO2.
- **Summary:** No measurement of interface disorder is given, and the SS and mobility data are consistent with a substantial trap or depletion contribution.

### F-03: The interface is pristine and defect-free

**Claim (verbatim).** "Crucially, because the substrate itself is crystalline and no top-gate dielectric is required, the MoS₂ interface remains pristine and defect-free." (p. 3)

**Internal evidence.** Asserted from the crystallinity of the substrate. The MoS2 flake is exfoliated, transferred with PDMS and sits on an HMDS layer (p. 4), in a process with an e-beam resist step; no characterisation of the interface or of its cleanliness is shown. The paper's own p. 11 analysis invokes defects in the MoS2 channel. The channel is a 42 nm flake, so most of its volume is away from the interface (Q-21); the interface argument for "atomically thin" channels (Abstract 1-2) is not the situation here.

**Alternatives.** Polymer residues, adsorbates and STO surface states (oxygen vacancies, termination) all affect such an interface.

**Strongest reading.** The substrate is a single crystal and no dielectric was deposited on the flake; the interface was not characterised.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, p. 4, p. 11
- **Would settle it:** cross-section or surface characterisation of the interface and a quantitative disorder measure (F-02).
- **Summary:** "Pristine and defect-free" is asserted, a HMDS layer lies at the interface and the paper's own analysis invokes defects.

### F-04: Excellent electrostatic control

**Claim (verbatim).** "This architecture delivers excellent electrostatic control over the channel" (p. 3)

**Internal evidence.** Fig. 2c gives a room-temperature SS of 641 mV/dec (10.8 times the thermal value), on/off of about 500 and a Vth of -3.4 V; Fig. 3d gives 135 mV/dec at 20 K, which is 34 times the thermal value at that temperature. The estimated gate capacitance is that of a 45-135 nm SiO2 gate oxide. The control is stronger than that of the 500 µm back gate, and SI-2 shows no lateral control on SiO2/Si (claim C-06). Compare MoS2 FETs with high-k gates reaching 66 mV/dec (C-004) and on/off 1e8 (C-004).

**Standard practice.** "Excellent" control would be shown against stated benchmarks (P-23, P-24).

**Strongest reading.** The lateral gates control the channel more strongly than the 500 µm back gate, and about as strongly as a 45-135 nm SiO2 gate oxide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 2c, Fig. 3d; C-004
- **Would settle it:** a benchmark of SS and on/off ratio at equal supply voltage against MoS2 FETs with high-k gates.
- **Summary:** Control is stronger than the back gate's and comparable to a thin SiO2 oxide, which does not meet "excellent".

### F-05: No exotic deposition, stacking or top gate

**Check.** The fabrication description (p. 4) lists exfoliation, PDMS dry transfer of the flake, HMDS spin-coating, e-beam lithography and Cr/Au deposition; no gate dielectric is deposited and no top gate is made. The flake is placed by a dry-transfer step, which some would call stacking, but no heterostructure is built. The statement holds in the sense intended.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fabrication description matches the statement; the flake is transferred, but no heterostructure is stacked.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: none
