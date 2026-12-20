# Reference [32]: Yarragolla et al., arXiv:2609.10799 (2026)

**Why it is on the reading list.** High priority in Phase 1; source of the device model and of every value in Fig. 6a; a Critical verdict on C-04 and Major verdicts on C-01, C-02, C-08 and C-09 rest on it.

## 1. Record

Record check: matches (S. Yarragolla, R. Lamprecht, T. Gergs, O. Gronenberg, H. Kohlstedt, T. Mussenbrock, J. Trieschmann, "On the physical origins of switching diversity in Cu-embedded SiOx memristive devices", arXiv:2609.10799; the version read is v2, updated 25 Sep 2026).
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2609.10799v2

## 3. What the source reports

- System, material or population: the same TiN/SiOx/Cu/SiOx/TiN devices; a reference device with two 4.6 nm SiOx layers (layers of about 2-6.5 nm in general).
- Method: a one-dimensional cloud-in-a-cell simulation with mobile oxygen vacancies, immobile Cu-related defects, Schottky injection and Poole-Frenkel transport; a parametric study of voltage amplitude, sweep rate and oxide thickness; seven parameter sets, one per response type.
- Conditions or regime: fixed oxide thickness of 9.2 nm for the seven sets; thickness varied between 6.2 and 12.2 nm in the parametric study.
- Main results: (a) Table 2 lists the seven sets. Vacancy density: 3e25, 5e25, 8e25, 3e26, 9e26, 3e27, 6e27 m^-3 (its Table S3 gives 8e26 for abrupt switching). Cu-related density: 8e25, 3e26, 4e26, then 5e26 m^-3 for the last four. Seven further quantities differ between sets: Cu-region thickness, its distance from the electrode, two Schottky barrier heights, background conductivity (3e-6 to 4.13e-3 S/m), permittivity (5.97 to 16.5) and the Poole-Frenkel prefactor (2.4e-6 to 8.4e-2). (b) Each simulated curve is "one representative simulation obtained using a physically plausible parameter set". (c) The Cu values are an assumption: "This assumption is reflected in the parameter sets in Table 2, where NdCu increases ... and is then kept constant". (d) The vacancy values were chosen with reference to the paper under review, which is its Ref. [34]: that study "reveals a nonlinear increase in oxygen-vacancy density from the wafer center toward the edge ... Accordingly, the values used for the device simulations were chosen to represent capacitive-type devices in the 10^25 m^-3 range". (e) Thinner oxide and higher stress move the response towards localized, filament-like conduction; small bulk voltage drop gives "capacitive/interface-type" behaviour. (f) Cu-particle areal density about 0.30 µm^-2, projected area 4.4e-3 µm^2 per particle.
- Limitations its authors state: the model is an effective 1D representation; parameters are effective, not unique microscopic constants; "the microscopic processes that drive the transition from interface-type to filamentary-type switching are still not sufficiently understood".

Supporting quotation (within the rubric's limit): "Accordingly, the values used for the device simulations were chosen to represent capacitive-type devices in the 10^25 m^-3 range, memristive behavior in the optimal 10^26 m^-3 range, and more resistive-type switching at higher densities approaching 10^27 m^-3." (Sec. 8, p. 18; exponents are printed as superscripts in the source)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. I, p. 4-5 | Simulations "suggested" that vacancy distributions and Cu incorporation influence the response types | A-09 |
| Sec. II B p. 9; Sec. V B p. 25 | Source of the model details and parameterization behind the "reconstructed" defect states | C-01, C-02, C-04, A-04 |
| Sec. III p. 17 | Deep vacancy traps and shallower Cu traps govern the electrical behaviour | F-05 |

## 5. Alignment

- Same system, material or population? Yes.
- Same regime? The parameter sets are for one oxide thickness (9.2 nm), while the paper applies them to films deposited for 32-145 s.
- Same quantity? Yes: Fig. 6a plots the source's Table 2 values (0.8 nm^-3 for abrupt switching, as in the source's Table S3).
- Experiment or theory, and does the paper treat it as the right one? Simulation with chosen parameters. The paper treats the values as reconstructed by inverse modelling; the source describes them as chosen and representative.
- Does the source report the opposite, or a null result? It does not contradict the paper's physics; it shows that the paper's two "reconstructed" relations (vacancy density against class, Cu density against vacancy density) are inputs.

## 6. Citation verdict

Supports in part. The source supports the statement that a model with these parameters reproduces the seven response shapes; it does not support their description as identified by inverse modelling, and it states that the Cu plateau is an assumption and that the vacancy values were chosen with reference to the paper under review.

## 7. Consequence

The verdicts on C-01 (Partially Supported), C-02 and C-09 (Unsupported), C-04 (Unsupported) and C-08 (Unsupported) were written with this source read; no later change.

Citation id in the citations table: C-001
