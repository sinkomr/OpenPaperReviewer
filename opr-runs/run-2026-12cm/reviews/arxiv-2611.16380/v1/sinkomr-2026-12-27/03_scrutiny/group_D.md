# 03 Scrutiny, group D: Current spikes and tunnelling interpretation

### D-01: Current spikes

**Claim (verbatim).** "the spike observed are specifically in the IRS regions of the devices" (Sec. 3.2, Fig. 2d-f; Abstract)

**Internal evidence.** Fig. 2d has one clear excursion of a single point near -0.79 V; Fig. 2e shows small bumps; Fig. 2f marks features of one point or a short plateau, comparable to unmarked jitter near 1.68 V. The text says they appear over 1000 cycles in all devices but the thinnest; only one sweep per device is zoomed. Page 11 also states that the set-region spike disappears after 10 cycles in the thinnest films.

**Literature.** None needed.

**Alternatives.** Contact noise of the tungsten probes, source-meter range changes, current limiting, sequential rupture and reconnection of filaments.

**Standard practice.** Repeat sweeps with occurrence statistics, finer steps, an independent instrument (P-10, P-11).

**Strongest reading.** Some sweeps show small non-monotonic current features near the switching transitions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d-f
- **Would settle it:** Occurrence rate and voltage histogram over many cycles and devices.
- **Summary:** Features exist in selected sweeps; recurrence is asserted.

### D-02: Tunnelling in SET

**Claim (verbatim).** "A dynamic tunnelling process is observed as an intermediate process before the conduction filament forms in the SET region" (Abstract)

**Internal evidence.** The observation is a current excursion. The only argument for tunnelling is a model in which the spike is an inserted Esaki-type term placed at the measured bias (Table S2: "placed at measured bias"). The paper reports that the spike disappears after 10 cycles in the SET region of the thinnest films (p. 11), the thickness that is modelled; the Conclusion speaks only of "the possibility of such a conduction process".

**Literature.** No source opened reports this mechanism; refs 42 and 43 do not contain it [C-001, C-002].

**Alternatives.** Partial filament formation and re-rupture, a second filament, contact or instrument transients. None is tested.

**Standard practice.** Temperature dependence, bias dependence over repeated cycles, time-resolved current, and a falsifiable prediction fixed before fitting.

**Strongest reading.** A small current excursion precedes the set jump in the sweep shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Table S2
- **Would settle it:** Time-resolved, temperature-dependent measurements of the excursion.
- **Summary:** Tunnelling is assumed in a fit, not tested.

### D-03: Tunnelling after RESET rupture

**Claim (verbatim).** "and following the snapping in the RESET region" (Abstract)

**Internal evidence.** The model's tunnelling branch "was restricted to V < 0 and to junctions that have not yet formed", so it says nothing about reset. Fig. 4b shows a simulated reset as steps with no spike.

**Literature.** None.

**Alternatives.** Sequential rupture of several conduction paths produces the reset steps.

**Standard practice.** Any test specific to tunnelling.

**Strongest reading.** Reset sweeps of some devices show small steps and bumps.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 19; Fig. 4b
- **Would settle it:** As for D-02, on the reset branch.
- **Summary:** No model or measurement supports tunnelling on reset.

### D-04: Carrier types

**Claim (verbatim).** "Thus, assist in formation of p-type … and n-type … forming free CFs" (Introduction; Sec. 3)

**Internal evidence.** The text calls oxygen-vacancy filaments p-type and Mn'Ti filaments n-type (p. 3, p. 11), yet the model (p. 17) gives the vacancy filament a donor concentration Nd and the metal-ion filament an acceptor concentration Na.

**Literature.** Oxygen vacancies are electron donors in SrTiO3-based oxides [C-007]; a negatively charged Mn'Ti is an acceptor by charge counting.

**Alternatives.** Not applicable.

**Standard practice.** Correct defect notation. The model of p. 17 already uses donor and acceptor correctly, and Eqs. 1-2 are symmetric in the two, so correcting the labels leaves the conclusions as they are.

**Strongest reading.** The two defect types would be donor (vacancy) and acceptor (Mn'Ti), the reverse of the labels.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3, 11, 17; C-007
- **Would settle it:** Correcting the labels and checking the junction polarity.
- **Summary:** Donor and acceptor roles are reversed against the model and defect chemistry.

### D-05: Where Mn goes

**Claim (verbatim).** "the rise of Mn signal indicates the accumulation of Mn based defects in the vicinity of top electrode" (Sec. 3.3)

**Internal evidence.** Page 10 expects Mn'Ti at the bottom electrode under negative top bias; each sweep ends at positive top bias, so Mn near the top (p. 14) is not by itself inconsistent. The "rise" compares a noise trace (Fig. 3h) with another noisy one in arbitrary units.

**Literature.** None needed.

**Alternatives.** Different acquisition time or surface condition.

**Standard practice.** Quantified ratios with a control electrode.

**Strongest reading.** Mn 2p intensity is easier to see in the after-switching spectra.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3h,l,p
- **Would settle it:** Atomic ratios on switched and unswitched electrodes.
- **Summary:** No quantified or normalised rise and no unswitched-electrode control.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
