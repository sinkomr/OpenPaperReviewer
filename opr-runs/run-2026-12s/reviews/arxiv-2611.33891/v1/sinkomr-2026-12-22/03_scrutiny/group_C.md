# Group C: cryogenic excitons and mechanism

### C-01: BX3 dominates doped band edge

**Check.** Fig. 3c shows the dominant line at 3.478 eV. Its measured top is flat (possible saturation or clipping), and the six-component fit has no stated constraints; the position of the maximum does not depend much on either.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3c
- **Summary:** The doped film shows a strong line at 3.478 eV.

### C-02: Eu stabilizes a distinct BX3

**Internal evidence.** The line is prominent in the Eu film and not fitted in the undoped control. One doped film is compared with one control; no Eu-concentration series of the line is shown at 5 K.
**Literature.** Strain-free GaN has its free exciton at 3.478 eV [C-011]; the paper's FXA at 3.491 eV implies about +13 meV shift. BX3 sits 13 meV below FXA.
**Alternatives.** An acceptor-bound exciton from an impurity or native defect introduced during Eu growth: from memory, acceptor-bound excitons in GaN lie roughly this far below FXA (not verified here). It would also account for a donor-acceptor band (C-04). Not excluded. The cited refs 56, 57 concern Er in Si, not GaN.
**Standard practice.** Intensity scaling with Eu content, or site-selective link to Eu emission (P-5, P-6).
**Strongest reading.** Eu-cell growth introduces a bound-exciton line at 3.478 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3c; C-011
- **Would settle it:** BX3 intensity against Eu concentration at fixed growth conditions, with impurity analysis.
- **Summary:** A new line appears in the doped film; its tie to Eu is not shown.

### C-03: 92 meV spacing

**Check.** Read from an enlarged Fig. 3d: 3.387, 3.294, 3.202, 3.111, 3.019 eV (±0.003), spacings 91-93 meV. The quoted ±0.7 meV has no stated derivation. Whether these are replicas of BX3 is judged in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 3d
- **Summary:** The marked features are spaced by 91-93 meV.

### C-04: strong coupling, seven replicas of BX3

**Internal evidence.** The paper gives S = 0.023 and states that replicas follow a Poisson distribution (p. 10). S = 0.023 is weak coupling. Poisson then gives I2/I1 = S/2 = 0.012 and a summed n = 2-5 intensity of 2.7e-4 of the zero-phonon line. Fig. 3d shows the "2LO" peak about 7 times taller than "1LO" (about 650 against 90 pixels), and Fig. 3b gives BX-nLO (2-5) = 2.1e5 against 7.8e4 for BX at 5 K, a ratio of 2.7: about 1e4 too large. The 2LO to 4LO peaks carry broad shoulders that the 1LO line lacks, and a similar broad progression near 3.29, 3.20, 3.11 eV appears in undoped GaN, which has no BX3.
**Literature.** GaN has an ultraviolet donor-acceptor/e-A band with its own zero-phonon line near 3.27-3.3 eV and LO replicas [C-001] [C-002].
**Alternatives.** A separate band starting at "2LO" (3.294 eV), with its own replicas, explains the line shapes, the intensities and the different temperature dependence; 3.478 − 2×0.092 = 3.294 is then a coincidence. Nothing in the paper excludes it. Its own ratios (roughly 0.9, 0.65, 0.5) would need a coupling of order one, so the identification is not demonstrated. Reabsorption could weaken the zero-phonon line but not the 2LO/1LO ratio. The authors could reply that the departure from Poisson is their non-equilibrium effect, but transfer out of the n = 2-5 states would weaken those lines, not strengthen them. Free-exciton replicas can have 2LO above 1LO, but from FXA at 3.491 eV the 2LO line would be near 3.307 eV (selection rule recalled, not checked). Multiphonon Raman under 325 nm would fall at 3.815 − n×0.092 eV, not at these energies.
**Standard practice.** One Huang-Rhys factor should describe one progression; power-dependent and time-resolved PL separate donor-acceptor bands (P-13, P-14).
**Strongest reading.** BX has a weak one-phonon replica near 3.387 eV, and a second, stronger 92 meV-spaced band starts near 3.29 eV.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 3b,d; p. 10; C-001; C-002
- **Would settle it:** Excitation-power and time-resolved PL at 5 K: a donor-acceptor band blueshifts with power and decays slowly, unlike BX3 replicas.
- **Summary:** The intensity pattern cannot be a BX3 progression: the coupling is weak and the 2LO-5LO set is far too strong.

### C-05: BX3+5LO matches 5D3 at 3.019 eV

**Internal evidence.** 3.478 − 5×0.092 = 3.018 eV. No absorption or PLE peak of 5D3 is shown in GaN, including at 3.019 eV (411 nm) in Fig. 3e.
**Literature.** A free-ion table gives 5D3 at 24390 cm^-1 = 3.024 eV [C-003]. The paper's own PLE peaks sit below free-ion values: 7F0→5D2 2.635 against 2.667 eV, 7F1→5D1 2.283 against 2.314 eV. Applying the same −31 meV shift puts 7F0→5D3 near 2.99 eV (my estimate; J-dependence of the shift and crystal-field splitting add some tens of meV). The paper cites a coordination-chemistry review [C-005], not read here. 7F0→5D3, odd J from J = 0, is forbidden in standard Judd-Ofelt theory [C-003].
**Alternatives.** A numerical near-coincidence with some level: the 5DJ and 5L6 levels are dense enough that one of n = 1-7 is likely to fall near one.
**Standard practice.** Resonance is shown by locating the level in the same host and seeing it in excitation (P-15).
**Strongest reading.** A PL feature at 3.019 eV lies within about 30 meV of where Eu 5D3 is expected.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 8, Fig. 2d, Fig. 3d; C-003
- **Would settle it:** Site-selective excitation locating 5D3 in GaN:Eu and its oscillator strength.
- **Summary:** The 3.019 eV level is not measured in this host, and the feature is not shown to be a BX3 state.

### C-06: PLE overlaps PL replicas one-to-one

**Internal evidence.** In Fig. 3e the PL has narrow peaks near 366, 376, 387, 398.5 and 411 nm. The 5 K PLE at 622 nm is a featureless plateau from 370 to about 395 nm that falls away to 420 nm, with no maximum at any of these wavelengths. The two curves also use separate log axes with different ranges. The only matching feature is the band-edge peak.
**Reply considered.** "Overlap" could mean only that both cover the same range; the next sentence claims a one-to-one correspondence. Absorption peaks at replica energies below the zero-phonon line would also need thermal phonons, absent at 5 K (B-04).
**Alternatives.** Coarse PLE resolution could blur peaks, but the step is stated as 0.1 nm and the peaks are about 11 nm apart.
**Standard practice.** An excitation channel through a state shows as a peak in PLE (P-13).
**Strongest reading.** Excitation at the band edge and, more weakly, over a broad sub-gap range feeds the 622 nm line.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 3e
- **Would settle it:** Higher signal-to-noise PLE with stated slit widths across 365-420 nm.
- **Summary:** The plotted PLE is smooth where the PL has its replica peaks.

### C-07: excitation exclusively via polaron states

**Internal evidence.** The premise is C-06. A featureless sub-gap excitation band is what defect or tail absorption gives, the channel the sentence rules out. Fig. 3e also shows excitation peaking at above-gap and exciton energies, orders of magnitude above the sub-gap plateau.
**Alternatives.** Carrier or exciton trapping at Eu-related defects, including donor-acceptor pairs near Eu, proposed earlier [C-006].
**Strongest reading.** Exciton-energy excitation reaches Eu.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: p. 9, Fig. 3e
- **Would settle it:** Site- and time-resolved excitation data distinguishing the channels.
- **Summary:** Rests on an overlap that is not there; a smooth sub-gap band points elsewhere.

### C-08: S = 0.023 and 0.016

**Check.** Fig. 3b at 5 K: BX-1LO/BX = 2.5e3/7.8e4 = 0.032 (±30%, log-axis reading), not 0.023; no method or uncertainty is given. Ref. 62 reports GaN quantum dots with S about 0.01-0.5 [C-010] (abstract), a different system. The order of magnitude (weak coupling) stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 3b; C-010
- **Would settle it:** The integration windows and ratio with uncertainty.
- **Summary:** Fig. 3b gives about 0.032; the agreement cited is with quantum dots.

### C-09: 2nd-5th features grow relative to BX

**Check.** Fig. 3b: BX-nLO(2-5)/BX is about 2.7 at 5 K and 100 at 50 K. The label 'replicas' is judged in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 3b
- **Summary:** Fig. 3b shows the ratio rising steeply.

### C-10: non-equilibrium phonon emission, directional transfer

**Internal evidence.** The data are integrated PL intensities. No phonon population is measured and no rate model is given. 'Higher-order replicas exhibit pronounced quenching' is not separately plotted. Eu intensities in Fig. 3b are flat up to about 60 K while the BX and 2-5LO signals fall, so the loss from these signals does not appear as a gain at Eu.
**Literature.** The ultraviolet band of GaN quenches sharply between about 80 and 180 K [C-001] (In-Mg co-doped GaN), much as BX-nLO does above 100 K.
**Alternatives.** Exciton dissociation removes BX and its 1LO replica quickly; a donor-acceptor/e-A band quenches on its own activation energy. This gives the observed trend with no Eu involvement.
**Standard practice.** Transfer is shown by donor lifetime shortening or acceptor rise time (P-6).
**Strongest reading.** The 2-5LO features quench more slowly than BX.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p. 9, Fig. 3b; p. 10; C-001
- **Would settle it:** Time-resolved PL of the 3.29-3.02 eV features and a matching rise at Eu levels, compared with an Eu-free film showing the same band.
- **Summary:** Different temperature dependence is expected if the 2LO-5LO set is a separate band.

### C-11: cascade BX3 → 5LO → 5D3

**Internal evidence.** The links are C-04, C-05, C-07 and C-10. In addition, BX3 is the lowest electronic state of its exciton: a replica at E − nħω is the photon energy left when the exciton recombines while n phonons are created, not a lower excited state the exciton can step down into and wait in. Phonon-assisted (Dexter-Förster) transfer is possible in principle, but its five-phonon weight at S = 0.023 is S^5/5! = 5e-11 in the Poisson picture the paper adopts, and the acceptor transition is nominally forbidden [C-003]. No rise-time or lifetime signature of the step is measured.
**Alternatives.** Trapping of carriers or excitons at Eu-defect centres, with transfer to 5DJ and phonons taking the excess.
**Strongest reading.** Above-gap and exciton-energy excitation produces Eu3+ emission.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04, C-05, C-07, C-10
- **Basis:** paper: p. 16, Fig. 5c; C-003
- **Would settle it:** Picosecond donor decay and Eu rise-time measurement with a resonance test (for example strain or AlGaN tuning of BX3).
- **Summary:** Each link fails: the phonon states, the resonance, the excitation match and the dynamics.

### C-12: 4f electron joins the bound exciton

**Check.** No measurement or calculation addresses the electronic configuration of the bound exciton, and no conclusion is derived from it beyond the mechanism already judged.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** A first-principles calculation of the Eu-bound exciton.
- **Summary:** Asserted with no evidence or calculation.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05, C-06, C-07, C-10, C-11
- Registry changes made in this phase: none
