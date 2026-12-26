# Group A: Background model and earlier work

### A-01: Stated black-body rate

**Claim (verbatim).** "In the case of a typical single-mode fiber, with Rfib ≈ 3 µm and NA = 0.14, one obtains ṅb ∼ 10−4 Hz for λ0 = 1064 nm, coinciding with experimental observations [9, 15]." (Sec. II, p.1)

**Internal evidence.** Recomputed from Eq. (1) at T = 300 K, R = 3 µm, NA = 0.14 (Ω = 0.0619 sr, A = 2.83×10⁻¹¹ m²). With the paper's stated window, λ0 ± nΔλ, n = 3, Δλ = 137 nm (total width 822 nm): 8.1×10⁻² Hz, about 800 times the stated value. Total width 274 nm (±Δλ) gives 7.2×10⁻⁵ Hz; 349 nm (±3σ with σ = 137/2.355) gives 2.3×10⁻⁴ Hz. Fig. 1 itself already reads about 5×10⁻⁴ Hz at 400 nm and rises with width, so at 822 nm it cannot be 10⁻⁴ Hz (P-3).

**Literature.** The arXiv version of [15] reports measured 1064 nm rates from 6.9×10⁻⁵ to 1.1×10⁻² counts/s with 5.3 % (σ) resolution, depending on the window and the energy estimator [C-005]. The value 10⁻⁴ is within that range for some windows. [9] was not opened.

**Alternatives.** The value may come from a window defined in σ rather than in FWHM (speculation; the text does not say). Neglect of fiber curling raises the calculated rate above what a curled fiber gives.

**Standard practice.** The energy window behind a quoted background rate should be stated and consistent (P-13).

**Strongest reading.** A 1064 nm background of order 10⁻⁴ Hz is consistent with measurements for a window of a few hundred nm; it does not follow from n = 3 with Δλ as the FWHM.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Sec. II, Fig. 1; C-005
- **Would settle it:** State the window actually used (FWHM or σ, and n) and recompute.
- **Summary:** Eq. (1) with the stated n = 3 and 137 nm FWHM gives 8×10⁻² Hz, not 10⁻⁴ Hz.

### A-02: Rates at 0.5 nm

**Check.** Recomputed: an ideal 0.5 nm passband gives 1.1×10⁻⁸ Hz (1064 nm) and 3.3×10⁻³ Hz (1550 nm), matching Fig. 1 and the quoted decades. It excludes out-of-band leakage and, at single-mode level, uses a geometric étendue of 1.55 λ² (1064 nm) and 0.73 λ² (1550 nm) rather than λ², a factor below 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 1
- **Summary:** Recalculation reproduces both decades for an ideal 0.5 nm passband.

### A-03: Earlier filters always cost efficiency

**Claim (verbatim).** "While the mitigation of black-body background by applying low temperature bandpass filters has been successfully demonstrated in the existing literature [19–23], it has always come at a cost of significant reduction in detection efficiency (η)" (Sec. II, p.2)

**Internal evidence.** The only support is Fig. 2, whose vertical axis is the whole system detection efficiency (nanowire times optics), not the efficiency lost to the filter (P-11).

**Literature.** In [19] the low system value (5.6 %) is set by the nanowire and its bias; the filters' insertion loss went from 1.2 to 2.7 dB on cooling [C-002]. In [21] it was 2.3 to 3.9 dB for 20 nm filters (2.3 % system efficiency) and 3.0 to 4.5 dB with a 100 GHz filter added [C-001]. Those are real losses of roughly half the light or more, not the 98 % that the plotted points suggest. In [22] the filtered device reached 56 % system efficiency against about 50 % for the unfiltered one at high dark-count rate [C-004].

**Alternatives.** None needed: this is a comparison of published numbers.

**Standard practice.** Compare filter insertion loss with filter insertion loss (P-11).

**Strongest reading.** Cold filters in fiber or bench form have cost 2.7–4.5 dB; an on-chip filter showed no clear efficiency cost.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-001; C-002
- **Would settle it:** A table of filter insertion loss alone, warm and cold, for each earlier work.
- **Summary:** An on-chip filter [22] kept high efficiency, and Fig. 2 mixes detector efficiency with filter loss.

### A-04: Literature points in Fig. 2

**Claim (verbatim).** "The figure displays the previously achieved NEPs for SSPDs using cryogenic optical filters implemented by Shibata et al. [19–21] and Yang et al. [22]." (Fig. 2 caption, p.2)

**Internal evidence.** Points read from Fig. 2 (P-14): Yang 2014 is plotted at (0.40 Hz, 0.56).

**Literature.** The arXiv version of [22] gives 52.4 % at 0.4 Hz and 56.2 % at 1 Hz (its Table 1); its abstract quotes 56 % with 1 Hz and the minimum NEP at 0.4 Hz [C-004]. The Shibata points agree with [C-001], [C-002], [C-003].

**Alternatives.** The published version of [22] could differ from the preprint; it was not opened.

**Standard practice.** η and rate should come from the same bias point (P-14).

**Strongest reading.** The Shibata points are as reported; the Yang point should be (0.4 Hz, 0.52) or (1 Hz, 0.56).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-004
- **Would settle it:** Replot the Yang point from one row of its table.
- **Summary:** The Shibata points match; the Yang point pairs an efficiency and a rate from different bias currents.

### A-05: In situ realignment as the only remedy

**Claim (verbatim).** "The only way to mitigate the resulting misalignment losses is to realign the system in situ in the cryogenic environment." (Sec. II, p.2)

**Internal evidence.** No measurement or argument is given that excludes a mechanically stable or athermal design.

**Literature.** [21] mounted bulk filters on a copper fiber-to-fiber bench at 3 K with no in situ alignment described; insertion loss rose from 2.3 to 3.9 dB (3.0 to 4.5 dB with a 100 GHz filter added) and the signal still passed [C-001]. [22] put the filter on the detector chip, with no alignment to lose [C-004].

**Alternatives.** Part of the loss in [21] may be filter passband shift; that does not change that the bench stayed coupled.

**Standard practice.** A claim that a method is the only one needs the alternatives tested (P-6).

**Strongest reading.** For this bench as built, in situ realignment was needed to keep any signal (Fig. 4).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-004
- **Would settle it:** A passive bench of matched or low-expansion construction, cooled with the same optics.
- **Summary:** A passively held cold filter bench had already worked at 3 K.

### A-06: Efficiency set by the filter

**Claim (verbatim).** "the quantum efficiency of TESs and superconducting nanowires can be close to unity [10, 24–26], and thus we assume that the overall η is (mostly) governed by the transmission coefficient of the applied filter." (Sec. II, p.2)

**Internal evidence.** Asserted. The paper's later NEP statements use η equal to the filter transmission.

**Literature.** The arXiv version of [10] reports (86 ± 1) % system detection efficiency for this group's module [C-006]; [15] lists analysis efficiencies of 44–88 % depending on the energy window [C-005].

**Alternatives.** Fiber, feedthrough and splice losses also enter η.

**Standard practice.** An efficiency budget would list coupling, detector and selection efficiencies.

**Strongest reading.** Filter transmission is the largest factor at 38 %, but η is lower than it by the detector (≈0.86) and selection efficiencies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-005
- **Would settle it:** A measured end-to-end efficiency with filter and TES in series.
- **Summary:** Detector and event-selection efficiencies of tens of percent or less are left out.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
