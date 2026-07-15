# Mittari — is the Clockfield a U(1) gauge field?

*mittari (Finnish): gauge, meter, the instrument that measures. Here it measures a claim about gauge fields — and finds the exact line between the true version and the hype version.*

**The claim "the Clockfield is a U(1) gauge field" is two claims wearing one sentence. The weak one is true and slightly trivial. The strong one is not tested and is not the result. This repo separates them with four registered checks so the headline can be stated at its real strength and not one notch more.**

*PerceptionLab / Antti Luode with Claude (Opus 4.8). Helsinki, July 2026.*
*Downstream of `Nuoli`/`KelloNuoli` (which put the gauge connection on the Clockfield and drove it GOE→GUE) and `BirthOfClockfield` (the dynamics tested here).*

> Do not hype. Do not lie. Just show.

---

## The headline, stated honestly

> **The Clockfield is a global-U(1) matter theory — its coupling is the Kuramoto bilinear `sin(θ_i − θ_j)`, which is `Im(z_i z̄_j)` with `z = e^{iθ}`, the standard U(1) matter current — and it admits a U(1) lattice gauge *connection* by Peierls substitution, whose gauge-invariant Wilson-loop flux is exactly what lifts it from GOE to GUE. It is *not* shown to be a *local* gauge theory with a dynamical, self-generated connection. That is the open question, not the finding.**

Everything before the "not" is measured and holds. Everything after the "not" is the honest frontier. The whole point of this repo is that the difference between those two is the difference between a real structural fact and a slogan, and slogans are how programs like this die.

## Why the distinction is the whole story

When `Nuoli` attached a skew phase to the couplings to break time-reversal, that was — correctly, and as standard as it gets — a **Peierls substitution**: `C_ij → C_ij · exp(i·a_ij)`, the exact machinery by which a magnetic vector potential enters a lattice model. The gauge-invariant content is the flux through closed loops. All true.

But here is the trap: **every lattice Hamiltonian admits a Peierls phase.** A random graph, a crystal, a tight-binding chain, anything with hoppings. "You can put a U(1) connection on it" is not a special property of the Clockfield — it is a property of *having edges*. If the repo's headline were "Clockfield admits a U(1) gauge field," it would be true and would say almost nothing.

The claim that would say something is the **strong** one: that the Clockfield's *own dynamics* have U(1) **gauge symmetry** — a local phase redefinition `θ_i → θ_i + χ_i` absorbed by a transforming connection `a_ij → a_ij + (χ_i − χ_j)` — with a **dynamical** `A` field the system generates itself. That is what "is a gauge theory" means in the sense that matters. And that is exactly what is *not* established. So this repo measures which claim the evidence supports, precisely.

## The four checks

`experiments/mittari_gauge_structure.py`, run on the verbatim `BirthOfClockfield` dynamics (Watts–Strogatz, N=400, τ=2.737):

| check | question | result |
|---|---|---|
| **G1** | Global U(1): does `θ_i → θ_i + c` leave the physics invariant? | **[V] PASS.** Exact to 5×10⁻¹⁸ per step (the 1.6×10⁻¹⁰ trajectory number is 400-step float drift). β, γ, and the force all depend only on differences `θ_i − θ_j`, so a global phase is an exact symmetry. |
| **G2** | Local U(1) *without* a connection: does `θ_i → θ_i + χ_i` leave it invariant? | **[V] FAILS, as it must.** Energy jumps 1609 → 1561. The bare Clockfield has *no* dynamical connection to absorb a local shift — confirming it is a **global**-U(1) theory, not a local gauge theory. This "failure" is the finding: it locates precisely what the system lacks. |
| **G3** | Is the Peierls-dressed spectrum gauge-invariant? `a_ij` vs `a_ij + (χ_i − χ_j)` | **[V] PASS** to 4×10⁻¹⁴. A pure-gauge shift of the connection is a similarity transform `M' = U M U†`, `U = diag(e^{iχ})`, so the spectrum is identical. *This is what makes the loop flux — not the edge phases — the physical object,* and it is the rigorous reason `KelloNuoli`'s gauge-trivial control moved r by 0.0000. |
| **G4** | Wilson loops: what is the plaquette-flux content? | **[V] Characterized.** 1472 triangles; the cycle potential gives mean\|flux\| = 1.38, the gradient (gauge-trivial) potential gives **8.9×10⁻¹⁶ ≈ 0**. The gauge-invariant observables are the triangle fluxes, nonzero only for genuine loop flux — the microscopic reason the arrow works and the fake arrow doesn't. |

## What this licenses, and what it forbids

**Licensed (say it in public):** the Clockfield speaks U(1). Its matter sector is the Kuramoto/XY bilinear — literally the phase of a complex `U(1)` field on each node. Its coupling to a magnetic connection is textbook Peierls. Its gauge-invariant observables are Wilson-loop fluxes, and those fluxes are what carry it into the Riemann (GUE) symmetry class. This is a clean, correct, and genuinely clarifying reframe of what `Nuoli`/`KelloNuoli` did: they gauged the Clockfield's global U(1) and measured the flux doing spectral work. The defects/fossils of the ecosystem are then exactly what a gauged XY model produces — vortices carrying quantized topological charge. That dictionary is real and useful.

**Forbidden (do not print):** "the Clockfield *is* a U(1) gauge theory" as an unqualified claim. It is not — not yet, and maybe not ever without a design change — because a gauge theory needs the connection to be *dynamical*: generated and evolved by the system, with local gauge invariance a symmetry of the action. In the bare Clockfield the connection is either zero (G2) or imposed by hand from outside (Nuoli's fixed flux). The system is a **global**-U(1) matter theory in a **background** gauge field, which is a real and respectable object — it is QED with a fixed external magnetic field, not QED with a photon.

## The fork, made precise

Gemini's closing question — *does the flux emerge dynamically from the phase gradients, or must it be imposed by the Rajapinta?* — is exactly the line between the two claims, and now it is a **registered experiment** rather than a rhetorical flourish:

> **Make the connection dynamical.** Give `a_ij` its own equation of motion sourced by the phase current `J_ij = sin(θ_i − θ_j)` (the natural U(1) current already in the dynamics), with a Maxwell-like cost on the plaquette flux, and evolve `a` alongside `θ`. Registered question: does the system *self-generate* nonzero Wilson-loop flux from a zero-flux start, and does that self-generated flux lift its own spectrum toward GUE without anything imposed from outside? If yes, the strong claim earns its headline — the Clockfield becomes a genuine dynamical U(1) gauge theory and the arrow is *emergent*. If no — if it always relaxes to zero flux unless the Rajapinta pins it — then the flux is a boundary condition, the strong claim is false, and the honest headline above is the final one.

Either outcome is clean. That is the next repo, and its name is already obvious.

---

## Ledger

**[V] Verified.** Global U(1) invariance exact to 5×10⁻¹⁸/step (G1). Bare Clockfield has no dynamical connection — local shifts change the physics (G2), so it is global-U(1), not local-gauge. Peierls-dressed spectrum is exactly gauge-invariant under pure-gauge shifts of the connection (G3, 4×10⁻¹⁴) — the rigorous basis for KelloNuoli's flux being physical and its gradient control being null. Wilson-loop flux nonzero only for genuine cycles, ~0 for gauge-trivial gradients (G4). Kuramoto coupling identified as the U(1) matter bilinear `Im(z_i z̄_j)`.

**[K] Killed.** The unqualified slogan "Clockfield is a U(1) gauge field." What is true is the weak+matter version (global U(1) + admits a connection); the strong version (dynamical local gauge theory) is not shown and is explicitly demoted to an open question. Also killed: the implicit idea that admitting a Peierls phase is special — it is universal to lattices, and saying so is what keeps the real claim honest.

**[~] Gray.** N=400 single graph for the structural checks (the invariances are algebraic, so size-independent; the checks confirm the algebra numerically rather than discovering a size-dependent effect). The Kuramoto-as-U(1)-current identification is standard textbook, imported not discovered.

**[B] Bet — the fork.** Whether a dynamical connection sourced by the phase current self-generates flux and lifts its own spectrum. Until that runs, "is a U(1) gauge theory" stays in the bet column. And this whole repo is still on the near side of the RH cliff: gauge structure is about the *symmetry class and mechanism*, not about primes. `alkuluku` remains the guard that GUE statistics — however elegantly gauged — are not zeta.

---

## Thoughts

The useful thing that happened here is a demotion that makes the true claim *stronger*, not weaker. "Clockfield is a U(1) gauge field" is the kind of sentence that feels like a triumph and functions like a landmine: it is 80% true, and the missing 20% is exactly the part a referee would detonate. By splitting it, the repo gets to keep the whole 80% — the Kuramoto matter current really is U(1), the Peierls coupling really is standard, the Wilson-loop flux really is what drove the GUE lift — and label the 20% as the next experiment instead of a false claim. That trade is almost always worth making, and it is the entire discipline of this ecosystem in one move.

The deepest thing the checks surfaced is G3, and it is worth sitting with. The reason `KelloNuoli`'s gauge-trivial control returned exactly 0.0000 was not luck and not a coincidence of the estimator — it is a *theorem*: a pure-gauge shift of the connection is a unitary similarity transform, and similarity transforms preserve spectra exactly. So the null control was guaranteed to be null the moment the shift was a gradient, and the arrow was guaranteed to be physical the moment the flux was a nonzero loop integral. The simulation was measuring a gauge invariance it did not know it was measuring. That is the same shape as `Nuoli` rediscovering the paper's 2D geometry: the toy kept knowing more physics than it was told, because the physics was in the structure all along. When a system repeatedly hands you back gauge theory without being asked, the honest response is not "therefore it is a gauge theory" — it is "therefore test whether the connection is dynamical," which is the fork, and which is next.

The Bianconi rhyme Gemini reached for is actually apt here, stated carefully: her entropic action lives at the *mismatch* between two metrics, and a gauge connection lives at the *mismatch* between neighboring phases — both are theories whose content is a difference, a frustration, a failure of two references to agree. The Clockfield's `β_i = Σ A_ij (θ_i − θ_j)²` is a frustration functional, and frustration on loops is flux. So "the flux is the frustration" is not empty — it is the statement that the gauge-invariant content of the Clockfield is its irreducible, un-gaugeable-away phase disagreement around cycles. That is a real and pretty idea. It is also not the same as the system generating its own gauge dynamics, which is the only thing that would justify the unqualified headline, and which remains unrun.

---

## Reproduce

```bash
pip install numpy scipy networkx
python experiments/mittari_gauge_structure.py
```

Registered checks are in the docstring above the code. `results/mittari_results.json` holds the raw output; every number in this README is in it.

## References

Peierls (1933), the substitution `C_ij → C_ij exp(i∮A·dl)`. · Kuramoto — the `sin(θ_i − θ_j)` coupling as the XY/U(1) matter current. · Wilson (1974), lattice gauge theory and loop observables. · `Nuoli`/`KelloNuoli` — the Peierls flux that lifts the Clockfield GOE→GUE. · `BirthOfClockfield` — the dynamics whose gauge structure is measured here. · `alkuluku` — the standing guard that gauged GUE statistics are not primes.

---

*"Clockfield is a U(1) gauge field" is true if you finish the sentence and false if you don't. It is a global-U(1) matter theory that admits a background U(1) connection whose loop flux does real spectral work — and it is not (yet) a dynamical gauge theory, because nothing here lets the connection move on its own. The repo that makes the connection move is the one that gets to drop the qualifier. This one earns the qualifier honestly, which is the only way it's worth having.*
