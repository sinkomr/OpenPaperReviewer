# Phase 3: Group D, Flux-trapping interpretation and conclusions

### D-01: Moats sequester flux

**Claim (verbatim).** "The results indicate that long slit-type moats used in the register effective sequester magnetic flux outside the active area of the register cells." (Sec. IV.C)

**Internal evidence.** The monitored cells worked at 2.0–4.0 mA in 174 cooldowns at about 1 µT. There is no layout without moats, no field variation, no cell-resolved thresholds and no imaging.

**Literature.** Slit moats are reported effective at such fields [C-002, C-005]; [27] also finds residual vortices pinned at defects [C-005]. This makes sequestration plausible.

**Alternatives.** Flux pinned at places that couple weakly, or leaving the film without the moats, would also give working cells. The monitored area holds only about 150 flux quanta.

**Standard practice.** A field sweep to the onset of failure, or a control without moats (P-4, P-15).

**Weight.** Sec. II.B rests slit-moat efficiency on earlier work, and the conclusion (Sec. V) claims only that the moats did not compromise operation, not that this experiment showed where flux went. A caveat on this sentence leaves the conclusions standing.

**Strongest reading.** The cells with these moats tolerated cooldowns at about 1 µT; that the moats took up the flux is likely from earlier work, not shown here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C; C-002; C-005
- **Would settle it:** Failure probability against cooling field, with and without moats.
- **Summary:** Operation is consistent with sequestration, but no measurement here separates it from other reasons for tolerance.

### D-02: Upper-margin changes from trapping outside moats

**Claim (verbatim).** "Small changes in the upper margin from cooldown to cooldown can be probably attributed to flux trapping outside the moats because the simulated effect of flux sequestration in the moats on the margins is much smaller [13]." (Sec. IV.C)

**Internal evidence.** The changes are up to at least 1 mA (C-04). No measurement links them to flux.

**Literature.** [13] simulates a 20 µm SFQ5ee cell and states its aim as the thresholds above which the register starts to work (PL, NL); its Table I summary names PU and NU in one sentence and PL and NU in the next, and its figure plots PL and NL [C-004]. It does not clearly quantify the upper threshold of this cell.

**Alternatives.** Field or noise changes in the cryocooler, the pass criterion, or bias drift; none is excluded.

**Standard practice.** Field dependence or cell-resolved location (P-15).

**Strongest reading.** Trapping outside moats is one possible cause; the word "probably" is not backed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: Figs. 7 and 8
- **Would settle it:** Upper threshold against cooling field, or a simulation of it for this cell.
- **Summary:** The cited simulation concerns a different cell and mainly the lower thresholds, and the changes are not small.

### D-03: Trapping affects only the upper threshold

**Claim (verbatim).** "flux trapping shifts the threshold of the correct →incorrect cells operation at large clock amplitudes while it does not affect the threshold for the incorrect →correct operation at low clock amplitudes." (Sec. IV.C)

**Internal evidence.** The sweep started at 2.0 mA and the paper says the lower margin of about 1.9 mA "was not probed". A shift of the lower threshold below 2.0 mA would be invisible. The sentence is conditional on D-02.

**Literature.** [13] simulates non-zero shifts of the lower thresholds from moat flux [C-004].

**Alternatives.** Lower-threshold shifts smaller than about 0.1 mA.

**Standard practice.** Sweep through both thresholds (P-5).

**Strongest reading.** Any lower-threshold shift stayed below 2.0 mA in the working cooldowns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.C: lower margin not probed
- **Would settle it:** Repeat cycling with the sweep starting near 1.5 mA.
- **Summary:** The sweep began above the lower threshold, so its stability was not measured.

### D-04: Six dead cooldowns attributed to the cryocooler

**Claim (verbatim).** "The circuit was not functional in the other six cooldowns, which we attribute to cryocooler issues." (Sec. V)

**Internal evidence.** Sec. IV.C offers only the clustering, pointing to "a common external cause". No temperature, pressure or field record is given.

**Literature.** None.

**Alternatives.** Flux trapping under changed field conditions, contacts, electronics; none is excluded. Cycle 47 is isolated from the cluster.

**Standard practice.** An excluded run needs an independently observed fault (P-12).

**Strongest reading.** Five of the six failures are correlated in time; their cause is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V; paper: Sec. IV.C
- **Would settle it:** Cryocooler and field logs for the six cycles.
- **Summary:** No observation of a cryocooler fault is reported.

### D-05: Moats and openings did not compromise operation

**Claim (verbatim).** "within the resolution of these measurements, neither the 0.5-μm-wide slit-type moats, occupying less than 2% of the circuit area, nor the small rectangular openings in the ground planes, used to increase the inductance of the stripline-type inductors and the mutual inductance of the AC clock transformers, compromised the operation of the monitored cells." (Sec. V)

**Internal evidence.** C-02 is solid: openings and moats did not stop the first 3 276 cells working at 2.0–4.0 mA in 174 cooldowns. Six cooldowns failed entirely, set aside by an unshown attribution (D-04). Above 4.25 mA behaviour depends on cooldown (C-04), which the paper itself probably ascribes to flux trapping. The "less than 2%" figure conflicts with the layout (A-09).

**Literature.** Consistent with slit-moat results at about 1 µT [C-002, C-005].

**Alternatives.** Trapping in openings that shifts only upper thresholds cannot be separated from trapping elsewhere.

**Standard practice.** No control without openings or moats and one field value (P-4); the paper states the field, the cell range and, in its next sentence, the need for higher fields.

**Strongest reading.** At about 1 µT, on one chip, the first 3 276 cells with these openings and moats worked over 2.0–4.0 mA in 174 of 180 cooldowns. Whether the other six or the upper-end changes involve flux trapping is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7 and 8; paper: Sec. V
- **Would settle it:** Cycling with logged conditions, a sweep across both thresholds and several fields.
- **Summary:** It holds for 2.0–4.0 mA in 174 cooldowns; six failures and the upper-margin changes are unexplained.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none (the abstract's ratio sentence is split as A-03 and A-04 in the registry)
