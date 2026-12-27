# Group D: Optical response

### D-01: Plasma edge in the far infrared

**Check.** Fig. 4(a): R is about 0.8 at the low-frequency end (about 130-150 cm^-1, where two phonon features sit), falls to about 0.4 by about 350 cm^-1 and stays near 0.4 to 0.45 above. The fall is a damped plasma edge: R does not reach 1 below the edge because the Drude scattering rate (about 150-255 cm^-1, Fig. 5b inset) is comparable to the screened plasma frequency (230-278 cm^-1) and the data stop at 130 cm^-1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** R drops from about 0.8 to about 0.4 between 130 and 350 cm^-1 in Fig. 4(a), as stated.

### D-02: Screened plasma frequency 230 to 278 cm^-1

**Check.** The loss-function peak in the Fig. 4(a) inset sits near 230 cm^-1 at 295 K and about 270-280 cm^-1 at 5 K. Fig. 5(b), right axis, gives 29 meV (295 K) and 34.5 meV (5 K), which are 234 and 278 cm^-1 (1 meV = 8.066 cm^-1). The values agree. No uncertainty is quoted in the text; the plot has small error bars. With the Drude damping comparable to omega_p^scr, the loss peak position is only approximately omega_p/sqrt(eps_inf), which the next claims use.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the screened plasma frequency is 234 cm^-1 at 295 K and 278 cm^-1 at 5 K by Fig. 5(b), matching the text.

### D-03: Temperature-dependent plasma edge and Drude response, consistent with transport

**Internal evidence.** The plasma edge shifts by about 20 % (234 to 278 cm^-1) from 295 to 5 K (Fig. 4a inset, Fig. 5b). The Drude term gives the optical dc conductivity of Fig. 5(a). Compared with the transport value read from the same figure, the optical value is lower by about 26 % at 300 K and 29 % at 200 K, 13 % lower at 100 K, 8 % higher at 35 K and 11 % lower at 5 K (my readings of the plot). Recomputing Eq. (3) from the plotted omega_p = 180 meV and gamma = 255 cm^-1 at 5 K gives about 138 S/cm, and at 295 K (150 meV, 150 cm^-1) about 163 S/cm, so the plotted parameters are consistent with Eq. (3). The shape is shared (a shallow minimum near 35 K) but the paper itself states that the minimum and the temperature dependence at about 35 K "are more pronounced in the transport data", i.e. the optical amplitude is smaller.

**Alternatives.** The optical sample (polished ab surface) and the transport crystals may differ; the Drude parameters are correlated with the broad L1 oscillator used "to describe the spectral width", and the data start at 130 cm^-1, below which the Drude fit is extrapolated (P-26).

**Strongest reading.** A temperature-dependent plasma edge and a Drude component whose dc limit agrees with the transport value within about 10-30 % and has the same qualitative temperature dependence, with a reduced amplitude.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** plasma edge shifts by about 20 % on cooling and the optical dc conductivity is within 8-29 % of the transport value with the same trend.

### D-04: Trend distinct from GdPtBi

**Check.** In [C-001] the Drude mode "narrows and loses its spectral weight in accordance with decreasing" screened plasma frequency as T goes to 0, so the plasma frequency falls on cooling in GdPtBi; in DyPtSb it rises (D-02). The claim is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** GdPtBi's plasma frequency falls on cooling [C-001], DyPtSb's rises.

### D-05: Absolute plasma frequencies slightly larger than GdPtBi

**Internal evidence.** In [C-001] the unscreened plasma frequency of GdPtBi is given as "nu_pl about 300 cm^-1 at 10 K" with epsilon_inf of 70-100, so the screened one is about 30-36 cm^-1. DyPtSb at 5 K has omega_p of about 180 meV (1450 cm^-1) and omega_p^scr of 278 cm^-1 (Fig. 5b). The ratios are 4.8 for the unscreened and 8-9 for the screened frequency, and 23 for the Drude spectral weight (omega_p^2). At higher temperature the ratio may be smaller, since GdPtBi's plasma frequency grows with T, but no GdPtBi value near 300 K is quoted in the text I read. "Slightly larger, but of the same order" understates a factor of about 5 at the lowest temperature.

**Literature.** [C-001], full text opened.

**Strongest reading.** The unscreened plasma frequency of DyPtSb at 5 K is within an order of magnitude of that of GdPtBi at 10 K but about 5 times larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-001
- **Would settle it:** a table of omega_p, omega_p^scr and epsilon_inf for both compounds at the same temperatures.
- **Summary:** DyPtSb's omega_p at 5 K is about 4.8 times GdPtBi's at 10 K, not "slightly larger".

### D-06: No clear linear-in-frequency conductivity at low energy

**Internal evidence.** The inset of Fig. 4(b) shows the 5 K sigma_1 (Drude D1, broad Lorentz L1 near 1000 cm^-1, phonons P1 and P2 near 135 and 155 cm^-1; data start near 130 cm^-1). From about 100 cm^-1 sigma_1 falls from about 0.11 x 10^3 to a flat 0.04-0.05 x 10^3 Ohm^-1 cm^-1 at 600-1500 cm^-1 and rises steeply above about 3000 cm^-1. There is no rise proportional to frequency in the measured range. No power-law or linear fit is shown. In GdPtBi [C-001] sigma_1 is linear from 50 to 800 cm^-1 at T <= 50 K and was measured down to 20 cm^-1 with a Lorentz extrapolation, with only a marginal free-carrier contribution. Here the Drude component (omega_p about 180 meV, gamma about 255 cm^-1) and L1 overlap the same window and could mask a weak linear term, and the measured range starts at about the Drude width.

**Literature.** [48]-[52] are cited for the characteristic power-law behaviour; [C-001] was read in full.

**Alternatives.** A chemical potential far from any node (2 mu above the window) removes the linear interband term from the measured range without removing the nodes [C-001]; Drude masking; the sample surface (polished ab) and its quality.

**Standard practice.** A null result is normally tested over the same window as the positive result, with the Drude component subtracted and a bound on the possible slope (P-26, P-28).

**Strongest reading.** In the measured range (130-2000 cm^-1) the 5 K optical conductivity shows a flat to decreasing background and no clear linear rise; this is an observation about the measured range, not a bound on a hidden linear term.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(b) shows no linear rise of sigma_1 between 130 and 2000 cm^-1; the window starts at 130 cm^-1 and a Drude tail overlies it.

### D-07: DyPtSb lacks the three-fold band crossings

**Internal evidence.** The inference is "the absence of such power-law behavior suggests". In [C-001] the linear sigma_1 appears when the chemical potential lies within the window of the triple points, so that the lowest interband threshold 2 mu lies below the measured range, and the authors note that other band structures can give a similar linear sigma_1 (multi-band cases). DyPtSb has a large Drude response (omega_p about 150-180 meV, carriers 10^18 cm^-3), so its chemical potential is away from any node; the absence of the linear term follows from that, and does not show that crossings are absent. The MBJGGA band structure the paper offers in support is the non-magnetic one, with a trivial order, while the paper's own GGA and FM calculations give a zero or small gap with inverted character (Section E), so the calculations do not settle the question.

**Alternatives.** Doping or defects shifting the chemical potential away from the crossings; strongly masking Drude weight.

**Strongest reading.** The optical data show that no GdPtBi-type linear interband conductivity is present in the measured window; they do not show that three-fold crossings are absent from the band structure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 4(b), 5(b), 6(c), S7; C-001
- **Would settle it:** ARPES or magneto-optics with the chemical potential determined, or a computed sigma_1 for the actual magnetic state at the measured Fermi level.
- **Summary:** the missing linear term shows the chemical potential is away from any crossing, not that the crossings are absent.

### D-08: Plasma frequencies increase on cooling

**Check.** Fig. 5(b): omega_p rises from about 150 meV at 295 K to about 180 meV at 5 K, omega_p^scr from about 29 to about 34.5 meV; the parameter omega_p comes from a one-Drude-term fit in which a Lorentz term (L1) describes the "broad low-energy to MIR region". The ratio omega_p/omega_p^scr is about 5.2 at both ends, implying epsilon_inf of about 27 (not stated). The rise is about 20 % and is consistent in the two independent quantities (fit and loss peak). The data starting at 130 cm^-1 leave the Drude fit partly dependent on extrapolation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** omega_p and omega_p^scr both rise by about 20 % on cooling in Fig. 5(b).

### D-09: Expected Drude-weight scaling in Dirac and Weyl semimetals

**Internal evidence.** Citations only.

**Literature.** [C-005] (Na3Bi film) gives n+p proportional to T^3 for temperatures above the Fermi temperature, where thermal excitation dominates, i.e. a regime statement. [C-002] (Tabert et al., arXiv version) obtains a Drude weight that tends to (pi^2/3) T^2 times a constant at high T, and in general contains mu(T)^2 plus that term; because mu(T) shifts with temperature at finite doping, the net weight can fall below its T = 0 value on warming. [C-004] (Cd3As2 films, 80-400 K) reports a quadratic temperature dependence of the Drude weight. [C-003] (TaAs) shows omega_p decreasing slowly on cooling and a scattering rate going as T^2; the T^2 there belongs to 1/tau, not explicitly to the Drude weight. The published version of [59] has an erratum (C-018), which I did not open.

**Alternatives.** Other regimes (T below mu/k_B) give a nearly T-independent or decreasing weight.

**Strongest reading.** The T^2 growth of the Drude weight is the high-temperature, charge-neutral limit and was observed in Cd3As2 films; TaAs shows only a slow decrease of omega_p on cooling; the sentence as written leaves out the finite-doping regime that the cited theory also covers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004; C-005
- **Would settle it:** state the regime (mu versus k_B T) in which W_D proportional to T^2 applies.
- **Summary:** W_D proportional to T^2 holds near neutrality at high T and was seen in Cd3As2; the cited theory also gives a decrease on warming at finite doping.

### D-10: The data argue against a dominant massless-Dirac contribution

**Internal evidence.** The three arguments are D-06 (observed, with a masking caveat), D-08 (observed) and B-09 (partly supported). The paper itself concedes that "multiband transport, a shifting chemical potential, band nonlinearities, and a temperature-dependent optical mass may renormalize the apparent Drude weight [60]". Illustration of the regime: for a single Dirac cone with the Hall densities of 1-3.4 x 10^18 cm^-3 and an assumed v_F of 10^5 m/s (not from the paper), E_F = hbar v_F (3 pi^2 n)^(1/3) is about 20-31 meV, i.e. a Fermi temperature of 240-355 K, so for much of the measured range k_B T is below or comparable to E_F and the T^2 regime of [C-002] does not apply; there the Drude weight is set by mu(T), which can decrease on warming [C-002]. So the observed omega_p trend does not discriminate between a doped Dirac system and an ordinary metal.

**Literature.** [C-012] (Rodionov and Syzranov) argues that impurities give a finite chemical potential, so that a Weyl semimetal behaves like an ordinary metal at temperatures well below that scale; it says nothing explicit about Drude-weight renormalisation, but supports the caveat that a doped Dirac system need not show the clean T^2 law. The statement that the data suggest "a low-carrier, narrow-gap semimetal or semiconductor-like state" is not specific: a finite Drude weight at 5 K means metallic carriers, whatever their origin.

**Strongest reading.** The optical data show a Drude-dominated low-energy response with no linear interband signature, so a dominant response from carriers at a Dirac point is not seen; they do not exclude Dirac-like dispersion at the Fermi level in a doped sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 5(b); C-002; C-012
- **Would settle it:** quantum oscillation phase and cyclotron mass, or ARPES, giving the dispersion at E_F.
- **Summary:** the trend is not discriminating at the doping implied; the null linear term is the stronger argument.

### D-11: Comparable optical responses predicted for related narrow-gap half-Heuslers [53, 54]

**Literature.** Abstract level only (full texts were not reachable). [C-010] (MCoSb, M = Ti, Zr, Hf) reports high reflectivity in the infrared and optically non-metallic behaviour with an optical gap of about 1 eV; [C-011] (LiSnAl and LiSiIn) reports narrow semiconducting gaps of 0.095-0.59 eV in DFT and strong low-energy absorption. These are interband calculations for gapped, non-magnetic semiconductors without free carriers, whereas the DyPtSb spectra are dominated at low energy by a plasma edge and Drude response (Fig. 4a, 4b). A qualitative resemblance (high infrared reflectivity, strong low-energy absorption) is therefore conceivable, and the abstracts cannot settle it. The compounds are unrelated to DyPtSb by composition, magnetism or rare-earth content, and the paper reports a gap of only about 15 meV (FM MBJ) or zero (GGA) in its own calculation.

**Alternatives.** None applies; this is a literature claim.

**Strongest reading.** Two DFT optical studies of non-magnetic half-Heusler semiconductors are cited; whether their spectra resemble the DyPtSb ones cannot be told from their abstracts, and the paper names no figure for the comparison.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010; C-011
- **Would settle it:** the spectra in the full texts of [53, 54], compared with Fig. 4(b).
- **Summary:** full texts of [53, 54] were not reachable; the abstracts describe gapped semiconductors and do not settle the comparison.

### D-12: Evolution of omega_p and gamma accounts for sigma_dc(T) and rho(T)

**Internal evidence.** The optical sigma_dc is computed from Eq. (3) with the fitted omega_p and gamma, so its temperature dependence is fixed by those two numbers by construction (reproduced above: 138 and 163 S/cm from the plotted values). omega_p^2 rises by 44 % and gamma by 70 % from 295 to 5 K, so sigma_dc(opt) falls by about 15 % between 295 and 5 K; the paper itself says the 35 K minimum and the temperature dependence are more pronounced in transport. The unexplained feature is that gamma increases by 70 % on cooling and then saturates, which is not the behaviour of a metal whose phonon scattering freezes out; the paper offers no mechanism (CEF or spin scattering would be candidates). The one-Drude-term fit in which L1 also contributes to the same energy range (Fig. 4b inset) makes gamma correlated with the oscillator, with no uncertainty quoted. The statement that this behaviour is "similar" to HoPdBi [6] is not checked (reference not opened).

**Strongest reading.** Eq. (3) relates the fitted omega_p and gamma to sigma_dc(opt), whose trend matches the sign of the transport trend with a smaller amplitude; whether gamma is physical is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5(a), 5(b), Eq. (3)
- **Would settle it:** Drude-Lorentz fits with uncertainties and a constrained extrapolation, such as measuring below 130 cm^-1.
- **Summary:** sigma_dc(opt) follows omega_p and gamma by construction and tracks transport with a smaller amplitude; the rising gamma on cooling is unexplained.

## Group D summary

- Verdicts: 6 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06, D-08 (used in D-10 and F-05)
- Registry changes made in this phase: none.
