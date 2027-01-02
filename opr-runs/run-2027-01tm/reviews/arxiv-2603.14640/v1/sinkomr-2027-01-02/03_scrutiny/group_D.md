# Group D: Chirality density, transport and significance

### D-01: NECD as a directly accessible, energy-dependent metric

**Claim (verbatim).** "From these deviations we define an energy-dependent normalized electron chirality density (NECD), a directly accessible metric of bulk electronic chirality." (Abstract)

**Internal evidence.** Eq. (1) defines a usable direction-and-length quantity. The data give a ratio of two polarization components at one momentum radius, not |⟨σ⟩| (claim A-04), and no energy scan.

**Literature.** Miki et al. propose circular dichroism to observe electron chirality [C-003].

**Alternatives.** Photoelectron versus initial-state spin (claim C-03).

**Standard practice.** Validation on controls and energy dependence (P-6, P-9).

**Strongest reading.** A direction cosine can be estimated from spin-ARPES in principle.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Eq. (1), Table 1
- **Would settle it:** Energy-resolved angles with passed controls.
- **Summary:** The definition stands; direct access to bulk chirality and its energy dependence are not shown.

### D-02: NECD falls from 1 at the KW point to ~0.8 at ~200 meV below

**Claim (verbatim).** "In RhSi, the NECD decreases from 1 at the Kramers-Weyl point to ~0.8 at ~200 meV below it." (Abstract)

**Internal evidence.** No measurement varies energy for one band and direction. Table 1 holds four azimuths; KW is read near −0.3 eV and W near −0.2 eV, on different bands. No datum exists at the Kramers-Weyl point (about −0.06 eV in Fig. 1b). '1' is an assumption, and the paper's own model gives 1/3 there for the physical spin (claim A-02). '~0.8' is the single azimuth 22° (0.79 ± 0.18, 0.77 ± 0.15); the other azimuths give 0.95–0.99, and no surface average is computed.

**Literature.** None.

**Alternatives.** Strongest reply: read as a direction cosine, 1 at the node follows from symmetry and 0.8 is measured. But 0.79 ± 0.18 and 0.77 ± 0.15 are only 1.2 and 1.5 σ below 1, their initial-state origin is open (claim C-03), and one momentum radius gives no energy dependence.

**Standard practice.** A series of energies at fixed azimuth, and an average over the surface (P-8, P-9).

**Strongest reading.** At 22° the direction cosine of the photoelectron spin is about 0.8 ± 0.15.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 1, Figs. 1b, 4; p. 2
- **Would settle it:** Angles at three or more binding energies and several azimuths, with |⟨σ⟩|.
- **Summary:** No energy dependence was measured, the value at the node is assumed, and 0.8 is one azimuth.

### D-03: First direct quantification of quasiparticle chirality

**Claim (verbatim).** "we directly quantify Weyl quasiparticle chirality in chiral crystals for the first time" (Introduction, p. 6)

**Internal evidence.** Four momenta in one quadrant of one kz plane are measured for each cone; this is not an iso-energy surface, which the abstract names as the gap. The values inherit claims A-04 and C-03.

**Literature.** Spin textures of chiral crystals were measured before [C-001, C-002, C-004], without this metric.

**Alternatives.** As in claim C-03.

**Standard practice.** Sampling of the 3D surface, or a symmetry argument for the sampled wedge (P-8).

**Strongest reading.** A first estimate of a spin-momentum direction cosine at four bulk momenta per cone.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 4, Table 1
- **Would settle it:** Measurements over kz and both quadrants with passed controls.
- **Summary:** Four in-plane points give a first estimate, not a surface-wide direct quantification.

### D-04: Model Edelstein response falls with integrated NECD

**Check.** My rebuild reproduces Fig. 1c: 1.000, 0.958, 0.862, 0.754. The stated co-variation is correct for the model; what causes it is judged under D-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, SI Section 2
- **Summary:** Reproduced from the SI Hamiltonian.

### D-05: NECD has predictive power for magneto-optical and transport responses

**Claim (verbatim).** "this experimentally grounded NECD provides predictive power for magneto-optical and transport responses of chiral materials, exemplified by the longitudinal Edelstein effect" (Abstract)

**Internal evidence.** No magneto-optical calculation or measurement appears. For transport, Fig. 1c varies one model parameter α, which changes spin direction and also band contours. In my rebuild at α = 30 the response is 0.754; with spin forced radial on the same contours it is 0.829; with α = 30 spins on the α = 0 spheres it is 0.911. So most of the fall comes from the contours, at unchanged spin direction. The two cones contribute with opposite sign (+0.079 and −0.168 at α = 0), so small area changes are magnified. Integrated |NECD| only moves from 1.00 to 0.96. The measured values (down to 0.77) lie outside that range and never enter the model. Only one energy, constant relaxation time. The paper says the model is simplified and shows a 'general trend' (p. 7), but the abstract claims predictive power without that limit; the co-variation itself is claim D-04.

**Literature.** Edelstein formalism cited as [29].

**Alternatives.** The response can be changed at fixed NECD, so NECD does not predict it.

**Standard practice.** Vary NECD and contour independently, over several models or DFT (P-17).

**Strongest reading.** In this one-parameter k·p family, response and integrated NECD fall together.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1c, SI Section 2
- **Would settle it:** A DFT Edelstein tensor compared with a contour-plus-|⟨σ⟩| decomposition across compounds.
- **Summary:** Nothing magneto-optical is shown, and most of the model's transport change comes from band shape, not spin direction.

### D-06: Tune NECD via EF and SOC to control the Edelstein effect

**Claim (verbatim).** "by comparing similar B20 compounds such as RhSi and CoSi, one can tune the EF position and SOC strength, thereby modifying the NECD, which affects the magnitude of the Edelstein response" (Discussion, p. 15)

**Internal evidence.** No calculation varies EF or SOC; no CoSi data.

**Literature.** None cited for the route.

**Alternatives.** EF and SOC change Fermi areas and the cancellation between cones, independently of NECD (claim D-05).

**Standard practice.** A calculation of both (P-9).

**Strongest reading.** A hypothesis worth testing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15
- **Would settle it:** Response and NECD computed versus EF and SOC.
- **Summary:** Proposed without calculation or data.

### D-07: 20 eV chosen for intensity

**Check.** Fig. S7 shows higher KW+W intensity at 20 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matrix-element choice is shown.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
