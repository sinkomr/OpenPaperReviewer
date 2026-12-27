# Group E: Meander TES, current distribution and Au fingers

Re-read for this group: p4–5; Figs. 4e–l, 5, S6, S8, S10. Sources: C-003, C-005.

### E-01: At 0 %Rn current is confined to the meander

**Check.** The raw DC flux (Fig. 4e) and |j| (Figs. 4i, S8x) follow the bilayer meander, peaking at ∼240 A/m along it, with little current in the fingers or banks.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Additional current crosses the bottom Au finger along a faint diagonal path at 0 %Rn

**Claim (verbatim).** See registry. (p4)

**Internal evidence.** Fig. S6a shows two faint diagonal stripes in the raw AC flux in the left half of the device, and Fig. S6e shows a faint diagonal |j| path in the lower left, at a few A/m against ∼24 A/m in the meander. The feature is in the raw flux, so it is not created by reconstruction. Linking it to superconductivity in the fingers relies on the weak finger DR (D-05).

**Literature.** C-005: fingers become diamagnetic once the meander is fully superconducting.

**Alternatives.** At 0 %Rn on the superconducting branch, an AC current could cross a finger resistively only if the finger path had negligible resistance compared with an all-superconducting meander path. So a visible AC current across a finger implies a superconducting (or inductive-only) path there. That supports the paper's reading. A diagonal stripe could also come from a scan artifact, but scan lines are horizontal and the stripe is diagonal.

**Standard practice.** One image; a repeat scan would be optional.

**Strongest reading.** As written, for one image.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S6a, S6e, 4a

### E-03: At 11 %Rn current follows the meander; AC current partly flows in proximitized bilayer near the leads

**Check.** Fig. 4j shows the DC current along the meander. Fig. S6f shows AC current mostly in the meander's central loop with some near the right-hand lead region. The wording matches the images, with the same qualitative, single-image caveat as E-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: At 40 %Rn current split between paths; AC current prefers the meander

**Check.** Fig. 4k shows DC current along the top lead-adjacent band, the right lead region and parts of the meander. Fig. S6g shows AC current concentrated in the meander's central loop with weaker current crossing between segments. The description matches. The AC sign reversal relative to 11 %Rn follows from the slope of Fig. 3b, as S4 explains.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: At 68 %Rn current spreads "relatively uniformly throughout the device"

**Claim (verbatim).** See registry. (p4)

**Internal evidence.** The raw DC flux (Fig. 4h) is broad. The reconstructed |j| (Figs. 4l, S8f) is not uniform. It is concentrated in a band along the top (about 30–45 A/m), in a lower horizontal band and in the right-hand lead region (up to ∼60 A/m), with the interior at about 10–15 A/m. The bands coincide with the regions that remain diamagnetic at 68 %Rn (Fig. 4d), which the paper itself points out in the next sentence (E-06). Compared with lower bias the current is much less confined to the meander, so "spreads" holds; "relatively uniformly throughout the device" does not describe the reconstruction.

**Literature.** Not needed.

**Alternatives.** Regularization smooths current; true non-uniformity could be larger, not smaller.

**Standard practice.** P-5: the figure should show what the text says.

**Strongest reading.** At 68 %Rn the current is no longer confined to the meander. It crosses the largely normal interior broadly but runs mainly in the superconducting bands next to the leads.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4d, 4h, 4l, S8f
- **Would settle it:** a line cut of |j| across the device interior at 68 %Rn, or rewording the sentence to match Fig. 4l.

### E-06: Bilayer adjacent to the leads remains superconducting, shortening the normal region

**Check.** DR bands along the top and bottom leads at 68 %Rn (Figs. 4d, S4d) are absent at 109.8 mK (Fig. S10a shows only the leads), and current runs along them (Fig. 4l). This is the same two-channel evidence as C-07 for the square device; C-005 shows the lead-adjacent enhancement at zero bias. The same caveat applies: local heating and current density could contribute and were not separated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: DR in Au fingers at 20 mK indicates proximity-induced superconductivity

**Claim (verbatim).** "A DR within the Au fingers indicates proximity-induced superconductivity (Fig. 5(a))." (p4)

**Internal evidence.** In Fig. 5a, at 20 mK and zero DC bias, the fingers are clearly diamagnetic (purple, about −10^1.3 Φ0/A against −10^2 for the bilayer), much stronger than at 62 mK (Fig. 4a). The bilayer next to them changes little between the two temperatures, so the change in the fingers is not explained by blur from the bilayer alone (D-05). The DR is weaker toward the Au banks, matching C-005.

**Literature.** C-005: "a finite DR also develops within the Au fingers… This indicates that at these temperatures, the superconducting MoAu bilayer proximitizes the Au fingers", reproduced by its GL model.

**Alternatives.** Blur (largely excluded by the temperature dependence, as above). The fingers are Au only; the only superconductor nearby is the bilayer, so proximity is the natural mechanism (CL-SUPERCONDUCTIVITY §6 satisfied by geometry).

**Standard practice.** Two temperatures and an independent opened source. A shielding fraction is not meaningful here.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 4a; C-005

### E-08: Current along the right edge at 20 mK; self-screening shapes it

**Claim (verbatim).** See registry. (p4)

**Internal evidence.** At 20 mK with 20 µA AC and zero DC bias, the AC flux (Fig. 5b) and |j| (Fig. 5c) show the current running down the right side of the device between the contacts, instead of along the meander as at 62 mK (Fig. 4i). For this path to exist, the current must cross regions that are Au-only at the right end of the meander segments (fingers or bank) without resistance, which agrees with E-07. With the whole region superconducting, current takes the lowest-inductance path, which is along the edge nearest the contacts. "Self-screening" is the name for that, as in the square device (C-04).

**Literature.** London screening (ref. 31, not opened); C-003 on self-fields in TESs.

**Alternatives.** An ohmic shortcut would also run along the right side; but at 20 mK, zero DC bias and on the superconducting branch the device has zero resistance, so this is a supercurrent distribution. The temperature (20 vs 62 mK) and the drive (20 µA AC vs 1.4 mA DC) both differ from Fig. 4i; the paper's explanation (fingers turn superconducting at low T) is the simpler one.

**Standard practice.** One image at one temperature; adequate for the qualitative claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5b, 5c, 4i

### E-09: MoAu bilayer proximitizes 10 µm-wide Au traces enough to support screening currents

**Claim (verbatim).** "This demonstrates that the MoAu bilayer can proximitize Au traces as wide as 10 µm sufficiently to support superconducting screening currents." (p4; repeated p5)

**Internal evidence.** Two observations support it. (1) The fingers show diamagnetic screening at 20 mK (Fig. 5a). The DR signal is itself the screening response to the field coil, so in the narrow sense the claim follows directly (E-07). (2) The transport supercurrent bypasses the meander along the right side (Fig. 5b,c), crossing Au-only regions (E-08). The second observation shows that some Au-only region supports supercurrent, but it does not show which: the right-hand 5 µm bank or the right-attached 10 µm finger. The full-width claim ("as wide as 10 µm") rests mainly on the DR across the finger width. At finger centres 5 µm from the bilayer, a field coil of 3–6 µm radius partly averages over the bilayer (S2). The strong temperature dependence between 62 and 20 mK and the GL modelling in C-005 argue that the finger interiors do superconduct. Only one device was measured, at one temperature (P-32).

**Literature.** C-005 reports DR in the fingers, calls it "somewhat surprising" for 10 µm width, and states that the full finger area becoming superconducting was "independently confirmed… by imaging the current distribution", referring forward to work like this. The two papers are from the same group, so they are not independent confirmation of each other.

**Alternatives.** (1) Blur: discussed; reduced but not removed for the finger centres. (2) Supercurrent through the bank rather than the fingers: does not affect the DR argument.

**Standard practice.** A finger-centre line cut compared with a modelled DR profile (for example with ref. 37's software, which the paper already uses) would make the full-width statement quantitative. The claim does not need this to stand in its qualitative form.

**Strongest reading.** As written: at 20 mK, 10 µm Au fingers in contact with the MoAu bilayer show superconducting screening. Whether the finger centres superconduct as strongly as the edges is not resolved at this resolution.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a–c, 4a, S2 text; C-005

### E-10: Indentation in current near the central Au finger due to inverse proximity from the right Au bank

**Check.** Fig. 5b shows a narrowing of the right-edge flux band at mid-height, and Fig. 5a shows a non-diamagnetic spot at the right edge at the same height. The current indeed steers around a weakly superconducting spot. Attributing that spot to inverse proximity from the right bank is plausible (C-005 reports DR suppressed near the banks). The spot also sits where the two leads approach each other at the right edge, so local geometry could contribute. The paper says "consistent with", and the observation itself holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-11: Redistribution in the zero-resistance state is hard to access by transport

**Check.** Both Fig. 4i and Fig. 5c are on the superconducting branch (0 %Rn), so transport measures zero voltage in both. C-003 inferred current paths from the resistive transition shape and self-field effects. Zero-resistance redistribution leaves no voltage signature, so the statement follows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 10 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-04, E-05, E-06, E-08
- Registry changes made in this phase: none
