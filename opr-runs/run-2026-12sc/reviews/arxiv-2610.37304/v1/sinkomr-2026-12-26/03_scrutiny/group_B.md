# Phase 3: Group B, Electron-phonon spectrum

### B-01: EPI-proportional dependencies

**Claim (verbatim).** "For contacts oriented in the 𝑎𝑏 plane, dependencies proportional to the electron-phonon interaction function were obtained" (Abstract; Figs. 2-3)

**Internal evidence.** Fig. 2a shows strong, low-noise structure in d²V/dI² at 12-65 meV, visible before any processing. That is a real strength. The curve in Fig. 3 follows from a background with its own maximum (A-06), a drawn 0-8 meV segment (A-05) and an imposed sum rule. One contact is shown here; the paper points to [21] (p. 8), where a second, 55 Ω NbSe2-NbSe2 contact gives a similar reconstructed function [C-012].

**Literature.** The reconstruction and the same figures of merit were published for NbSe2 in 2012 [C-001], with two resistances of one contact (750 and 1100 Ω) giving similar peak positions, which adds some reproducibility. [C-002] states that no normal-state curve is available for the c contact; [C-001] states that the ab contacts have a 'dirty core' and no normal-state phonon structure.

**Alternatives.** Non-spectral structure from critical current or local non-equilibrium can occur at finite bias [C-009]; no temperature or field dependence is shown to separate it (P-23).

**Standard practice.** A normal-state or field-dependence test and stated contact statistics (P-17, P-19, P-23).

**Strongest reading.** A processed curve with reproducible peaks at about 12, 18, 24, 30, 37 and 59 meV, several of which below 33 meV match a model phonon density of states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-001; C-002; C-012
- **Would settle it:** d²V/dI² of the same contact above Tc or in a field above Hc2, and the temperature dependence of each peak.
- **Summary:** Phonon-like peaks appear after subtraction and integration, but proportionality to the EPI function is not established: one contact here (a second in [21]), no normal-state reference, drawn low-energy part.

### B-02: Perfect agreement with theory

**Claim (verbatim).** "which agree perfectly with the theoretical calculation." (Abstract; Fig. 3)

**Internal evidence.** Fig. 3, read at 350 dpi: below 20 meV the peaks near 12 and 18 meV sit close to density-of-states features, and there is a feature at 30 meV in both, but heights and widths differ and the 24 meV maximum of the data has no counterpart. At 45 meV curve 1 is about 8 Ω and curve 3 about 25 Ω; at 49 meV 0.5 Ω against 12 Ω; at 59 meV 23.5 Ω against narrow spikes of about 2-11 Ω. Curves 2 and 3 also have no common stated scale with curve 1, and no calculated EPI function (which weights the density of states by an energy-dependent coupling and transport factor) is shown.

**Literature.** [C-001] reported the same comparison and said the convolution "coincides perfectly in a form" with the data; its stated exception at 60 mV is to the match with calculated dispersion curves, not to the convolution.

**Alternatives.** The partial agreement below 10 meV is inherited from the drawn segment (A-05).

**Standard practice.** A calculated point-contact EPI function with a stated normalization and a residual (P-5, P-12).

**Strongest reading.** Several peak positions below 33 meV agree with a model phonon density of states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** A calculated g(ω) including two-phonon terms with a fixed relative weight, overlaid with residuals.
- **Summary:** Some peak positions agree below 33 meV, but the agreement is far from perfect; above it the calculated curve misses the minimum at 49 meV and the peak at 59 meV.

### B-03: Features extend to twice the cutoff

**Claim (verbatim).** "the features on the experimental curves associated with the electron-phonon interaction extend to energies twice the cutoff energy of the phonon spectrum" (Abstract; Sec. 4.1; Fig. 3)

**Internal evidence.** Structure up to about 65 meV is plainly present in Fig. 2a, and the model density of states of [15] ends at 32.7 meV. Further structure near 83 meV and a step above 80 meV are attributed to other causes (B-08).

**Literature.** [C-001] says literature values for the NbSe2 phonon energy scale 'vary greatly' and notes that dispersion calculations in another model reach higher than 32 meV, with flat branches matching several of these peaks. [15] was read only as an abstract [C-011], which reports agreement with neutron, acoustic and optical data. [C-012], cited on p. 8, shows structure to about 65 meV in a second, 55 Ω NbSe2-NbSe2 contact, so the extent of the structure is not peculiar to one contact.

**Alternatives.** Single-phonon structure from optical modes above 32 meV; non-spectral critical-current or non-equilibrium structure at high bias [C-009]. Neither is tested.

**Standard practice.** Independent measurement or calculation of the phonon cutoff, and temperature or field dependence (P-10, P-23).

**Strongest reading.** The second derivative of this contact has reproducible structure up to about 65 meV, twice the cutoff of the model used.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3; C-001; C-012
- **Would settle it:** Temperature and field dependence of the 37-64 meV peaks, and a first-principles phonon density of states.
- **Summary:** Structure to about 64 meV is visible in the data; that it is electron-phonon structure beyond the true phonon cutoff rests on one model density of states.

### B-04: Same order of amplitude

**Check.** Read from Fig. 2b: about 22 at 9, 11 at 17, 8 at 28, 7 at 36 and 4.7 ΩA⁻¹ at 57 meV. In Fig. 3 the peaks are 85, 68, 51, 40 and 24 Ω. These are within one order of magnitude. The statement is about the processed curve of one contact; what causes the structure is B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3
- **Summary:** Peaks after subtraction are 5-22 ΩA⁻¹ from 9 to 60 meV in Fig. 2b and within a factor of about four in Fig. 3.

### B-05: Two-phonon origin demonstrated

**Claim (verbatim).** "It has been theoretically demonstrated that the features at energies exceeding the boundaries of the phonon density of states are caused by two-phonon scattering processes" (Abstract; Sec. 4.1, 5)

**Internal evidence.** The only theoretical input is 'a convolution obtained from the phonon state density function' (curve 3). No matrix element, no amplitude relative to the one-phonon term, no derivation for reabsorption by Andreev electrons. The data end near 64 meV, close to twice the model cutoff; that is the one consistency check, a single number resting on one model density of states, and it does not fix the mechanism. Its shape disagrees with curve 1 (B-02, B-06).

**Literature.** [C-001] published the same comparison and wrote that the convolution 'coincides perfectly in a form' with the data, 'however so high intensity of two-phonon processes is unclear to us'; it also offered flat branches of a calculated dispersion as another explanation of the higher peaks. Neither reservation appears in the present paper.

**Alternatives.** Single-phonon modes above the model cutoff; non-spectral critical-current or non-equilibrium structure [C-009]; background-related structure. None is excluded by a measurement.

**Standard practice.** A tier-3 claim needs a quantitative second-order calculation and measurements that separate spectral from non-spectral features (P-9, P-10, P-23).

**Strongest reading.** Two-phonon processes are one candidate for structure between 33 and 65 meV.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** A second-order calculation predicting shape and relative weight, plus measured temperature, field and resistance dependence of the high-energy peaks.
- **Summary:** A self-convolution of the density of states, with free scale, is not a calculation of a scattering process and does not match the high-energy data.

### B-06: Convolution describes the whole range

**Claim (verbatim).** "perfectly describes the experimental curve across the entire energy range." (Sec. 5; also Sec. 4.1)

**Internal evidence.** Numbers as in B-02. Curve 3 is a broad hump peaking near 39 meV with a shoulder near 44 meV; curve 1 has peaks at 37.5 and 59 meV and a minimum at 49 meV. Below 30 meV curve 3 is small and describes nothing.

**Literature.** [C-001] described the convolution as coinciding 'perfectly in a form' with its data; that is a visual statement with no residual, and Fig. 3 here does not bear it out.

**Alternatives.** None needed: the comparison is visual and direct.

**Standard practice.** A stated goodness of fit (P-5).

**Strongest reading.** The convolution has weight in the same 33-65 meV interval as the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Residuals of data minus one- and two-phonon model.
- **Summary:** At 49 meV the data fall to about zero while the convolution does not, and the 59 meV peak has no counterpart.

### B-07: Why only NbSe2

**Claim (verbatim).** "for previously studied superconductors, two-phonon scattering processes on Andreev electrons were not observed, and their existence in 2𝐻 − 𝑁 𝑏𝑆𝑒2 appears to be related to the short coherence length in this compound." (Sec. 4.1, p. 8; Conclusion 1)

**Internal evidence.** No scaling of the two-phonon intensity with coherence length is given, and no comparison material is measured.

**Literature.** [C-002] states that two-phonon intensity also depends on a translucent barrier in the normal state, a different route to large relative intensity.

**Alternatives.** Barrier or contact geometry, or a misassigned single-phonon or non-spectral structure.

**Standard practice.** A scaling argument with numbers, or a second material (P-10).

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p. 8; C-002
- **Would settle it:** An estimate of the two-phonon to one-phonon ratio as a function of coherence length, tested on a second compound.
- **Summary:** No calculation or comparison links the coherence length to the two-phonon to one-phonon ratio, and the two-phonon assignment itself is not established.

### B-08: Step above 80 meV

**Claim (verbatim).** "The step on curve 1 at energies above 80 meV is associated with the transition of the superconductor’s contact region to a non-equilibrium state" (Sec. 4.1, p. 8)

**Internal evidence.** The step is visible in Fig. 3 curve 4 and Fig. 7 shows a change of slope near 80 meV.

**Literature.** [C-002] analyses jump-like non-equilibrium transitions in Ta-Cu and in c-oriented NbSe2 contacts at a few meV.

**Alternatives.** Heating or a second contact region.

**Standard practice.** Temperature, field and resistance dependence (P-23).

**Strongest reading.** A plausible assignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3; C-002
- **Would settle it:** Dependence of the step position on temperature and field.
- **Summary:** A step is observed; the non-equilibrium explanation is carried over from other contacts and not tested here.

### B-09: Features as a condition on gap data

**Claim (verbatim).** "it is necessary and sufficient that the point contact under study exhibit sharp phonon features." (Sec. 5, p. 12)

**Internal evidence.** The argument is that the gap and EPI signals come from the same volume. No contacts with and without features are compared.

**Literature.** [C-003] (Zn) finds Andreev spectra well fitted by BTK with and without EPI features and says such features are evidence of contact quality; for Zn, with a large coherence length, this argues against necessity, though it does not transfer directly to NbSe2. [C-001] describes these NbSe2 contacts as having 'a dirty core with a strongly distorted lattice' while showing the phonon features, which argues against features certifying the whole volume. The same source argues that the excess current also comes mainly from the ordered edges, which would support the authors, but states this as an assumption.

**Alternatives.** Features can come from the ordered periphery while current crosses a disordered core.

**Standard practice.** A set of contacts scored for phonon sharpness against fitted gap values (P-11, P-17).

**Strongest reading.** Sharp phonon features indicate that part of the probed region is ordered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12; C-001; C-003
- **Would settle it:** Gap fits and phonon sharpness for a series of contacts.
- **Summary:** Neither necessity nor sufficiency is tested, and the earlier description of these contacts has sharp features together with a strongly distorted core.

### B-10: Criterion for an undisturbed lattice

**Claim (verbatim).** "A criterion for the undisturbed nature of the crystal lattice in the region where gap features form has been found." (Abstract; Sec. 5)

**Internal evidence.** Sec. 5 states two forms: sharp phonon features, and the presence of features above the density-of-states cutoff, since 'not all experimental curves exhibit this behavior'. The curves that lack them are not shown, counted or characterized, and no independent measure of lattice order is compared.

**Literature.** That point-contact EPI features show contact quality is stated by [C-003], and [C-002] makes a related statement about non-equilibrium features.

**Alternatives.** Curves may differ because of contact resistance, orientation, barrier or background choice.

**Standard practice.** An independent disorder measure or a controlled damaged contact (P-7, P-11).

**Strongest reading.** Visible phonon features show that some of the probed volume retains enough order to produce them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5; C-003; C-001
- **Would settle it:** Contacts with deliberately damaged surfaces compared with cleaved ones, scored by both criteria.
- **Summary:** Phonon features as a quality indicator are known practice; the paper does not test its own criterion, including the presence of high-energy features.

### B-11: Confirms the hypothesis of [22]

**Claim (verbatim).** "This experimentally confirms the hypothesis put forward in [22] regarding the decisive role of the undisturbed metal in the formation of the gap feature." (Sec. 5, p. 12)

**Internal evidence.** The sentence follows from recovering phonon features in NbSe2 and Nb in the superconducting state.

**Literature.** [C-003] discusses Zn contacts where Andreev spectra survive although the EPI spectrum is poor, attributed to a large coherence length.

**Alternatives.** Not applicable.

**Standard practice.** A comparison with the metal deliberately disturbed (P-7).

**Strongest reading.** The observations are compatible with the hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5; C-003
- **Would settle it:** Gap features from contacts with controlled surface damage.
- **Summary:** No experiment varies the state of the metal, so nothing here tests the hypothesis.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
