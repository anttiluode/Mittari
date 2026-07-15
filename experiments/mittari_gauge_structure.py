"""
MITTARI -- is the Clockfield a U(1) gauge theory, or just a lattice that
admits a Peierls phase (which every lattice does)?
======================================================================
Gemini's claim: "Clockfield IS a U(1) gauge field." The honest question
is which of two very different statements that means:

  WEAK (trivially true of ANY lattice Hamiltonian): you can Peierls-
    substitute a phase onto the couplings, C_ij -> C_ij exp(i a_ij), and
    the gauge-invariant content is the loop flux. Nuoli/KelloNuoli already
    used this. True, but it says nothing special about the Clockfield --
    a random graph, a crystal, anything admits it.

  STRONG (a real structural claim, mostly UNTESTED): the Clockfield's own
    dynamics have U(1) GAUGE SYMMETRY -- a local phase redefinition
    theta_i -> theta_i + chi_i, with the connection transforming
    a_ij -> a_ij + (chi_i - chi_j), leaves the physics invariant; and the
    gauge-invariant observables are exactly the loop fluxes (Wilson loops).

This file tests the STRONG claim with four registered checks. The point is
to find the LINE between what is proven and what is hype, so the repo can
state the headline at exactly the strength the evidence supports and not
one notch more.

Physics recap of the Clockfield update (BirthOfClockfield, verbatim):
  beta_i  = sum_j A_ij (theta_i - theta_j)^2      local frustration
  gamma_i = 1/(1 + tau beta_i)^2                  clock rate (Clockfield)
  accel_i = gamma_i^2 * sum_j A_ij sin(theta_i - theta_j)
Note the force is sum_j A_ij sin(theta_i - theta_j): the Kuramoto form.
Kuramoto coupling sin(theta_i - theta_j) is the imaginary part of
z_i zbar_j with z=e^{i theta} -- the standard U(1) matter bilinear.

=== REGISTERED CHECKS ===

G1  GLOBAL U(1) INVARIANCE (should PASS -- necessary, not sufficient).
    theta_i -> theta_i + c (same c all nodes). beta, gamma, and the sin
    force are all functions of DIFFERENCES theta_i - theta_j, so a global
    shift is exact symmetry. Evolve two copies (base, globally shifted),
    compare order parameter and energy trajectories.
    PASS: max trajectory divergence < 1e-10.

G2  LOCAL U(1) WITHOUT A CONNECTION (should FAIL -- this is the whole
    point). theta_i -> theta_i + chi_i with chi_i site-dependent and NO
    compensating connection. If the bare Clockfield were already a gauge
    theory with a dynamical connection, local shifts would be absorbed.
    They are not: the difference theta_i - theta_j changes by chi_i - chi_j,
    so beta and the force change. Measure the induced energy change.
    EXPECTED: large. This shows the bare Clockfield is a GLOBAL U(1)
    theory, NOT a local gauge theory -- it has no dynamical A field.

G3  GAUGE INVARIANCE OF THE PEIERLS-DRESSED SPECTRUM (the real test of
    the WEAK claim, done honestly). Build M with connection a_ij, and M'
    with a_ij + (chi_i - chi_j) (a pure gauge transformation of the
    connection). Their spectra must be IDENTICAL: a gauge transformation
    is a similarity transform M' = U M U^dagger, U=diag(e^{i chi}).
    PASS: max eigenvalue difference < 1e-9. This is what makes the loop
    flux -- not the edge phases -- the physical object.

G4  WILSON-LOOP CONTENT (characterize, not pass/fail). Compute the flux
    through each triangle (3-cycle) of the graph for the cycle-potential
    used in KelloNuoli; report the distribution. A genuine gauge field's
    observables are these plaquette fluxes. Report mean|flux|, and confirm
    the gradient (gauge-trivial) potential gives ZERO triangle flux while
    the cycle potential gives nonzero -- the microscopic reason K4 worked.

Verdict logic: if G1 pass, G2 fail-as-expected, G3 pass, G4 shows nonzero
loop flux only for the cycle potential, then the HONEST headline is:
"the Clockfield is a global-U(1) matter theory that admits a U(1) lattice
gauge connection; gauge-invariant flux is what drives it to GUE" -- NOT
"the Clockfield is a U(1) gauge theory" (which would require a dynamical,
self-generated connection, tested separately and NOT claimed here).

Do not hype. Do not lie. Just show.
"""
import numpy as np, json
import networkx as nx
from numpy.linalg import eigvalsh

TAU, DT = 2.737, 0.045

def make_graph(N=400, k=8, p=0.15, seed=1):
    G = nx.watts_strogatz_graph(N, k, p, seed=seed)
    return nx.to_numpy_array(G)

def clock_step(theta, theta_old, A):
    d = theta[:, None] - theta[None, :]
    d = np.arctan2(np.sin(d), np.cos(d))
    beta = np.sum(A * d**2, axis=1)
    gamma = 1.0 / (1.0 + TAU * beta + 1e-12)**2
    force = np.sum(A * np.sin(d), axis=1)
    v = theta - theta_old
    new = theta + v + DT**2 * (gamma**2) * force
    return np.mod(new, 2 * np.pi), theta.copy()

def energy(theta, A):
    d = theta[:, None] - theta[None, :]
    return float(np.sum(A * (1 - np.cos(d))) / 2)

def order_param(theta):
    return float(np.abs(np.mean(np.exp(1j * theta))))

def evolve(theta0, A, steps=400):
    theta, theta_old = theta0.copy(), theta0.copy()
    R, E = [], []
    for _ in range(steps):
        theta, theta_old = clock_step(theta, theta_old, A)
        R.append(order_param(theta)); E.append(energy(theta, A))
    return np.array(R), np.array(E)

rng = np.random.default_rng(0)
A = make_graph(seed=1)
N = A.shape[0]
theta0 = rng.uniform(0, 2 * np.pi, N)
out = {}

# ---- G1: global U(1) invariance
c = 1.234
R0, E0 = evolve(theta0, A)
R1, E1 = evolve(np.mod(theta0 + c, 2 * np.pi), A)
g1 = float(max(np.abs(R0 - R1).max(), np.abs(E0 - E1).max()))
out['G1_global_U1'] = dict(max_divergence=g1, passed=bool(g1 < 1e-10))
print(f"G1 global U(1): divergence={g1:.2e}  pass={g1<1e-10}")

# ---- G2: local shift WITHOUT connection (expected to change physics)
chi = rng.uniform(0, 2 * np.pi, N)
E_base = energy(theta0, A)
E_shift = energy(np.mod(theta0 + chi, 2 * np.pi), A)
out['G2_local_no_connection'] = dict(
    energy_base=round(E_base, 3), energy_shifted=round(E_shift, 3),
    changed=bool(abs(E_base - E_shift) > 1.0),
    reading="bare Clockfield is GLOBAL U(1), has no dynamical connection")
print(f"G2 local w/o connection: E {E_base:.1f} -> {E_shift:.1f} "
      f"(changed={abs(E_base-E_shift)>1.0}, as expected)")

# ---- G3: Peierls spectrum gauge invariance (equilibrate first)
th, tho = theta0.copy(), theta0.copy()
for _ in range(1500):
    th, tho = clock_step(th, tho, A)
d = th[:, None] - th[None, :]
M = -A * np.cos(d); np.fill_diagonal(M, np.sum(A * np.cos(d), axis=1))

a_cycle = rng.standard_normal((N, N)); a_cycle = (a_cycle - a_cycle.T) / np.sqrt(2)
a_cycle *= (A != 0)
chi2 = rng.standard_normal(N)
a_gauge = a_cycle + (chi2[:, None] - chi2[None, :]) * (A != 0)   # pure-gauge shift

def peierls(M, a):
    Mc = M.astype(complex) * np.exp(1j * a)
    return 0.5 * (Mc + Mc.conj().T)

ev_a = eigvalsh(peierls(M, a_cycle))
ev_b = eigvalsh(peierls(M, a_gauge))
g3 = float(np.abs(np.sort(ev_a) - np.sort(ev_b)).max())
out['G3_peierls_gauge_inv'] = dict(max_eig_diff=g3, passed=bool(g3 < 1e-9))
print(f"G3 Peierls gauge invariance: max eig diff={g3:.2e}  pass={g3<1e-9}")

# ---- G4: Wilson-loop (triangle) flux content
G = nx.from_numpy_array(A)
triangles = [c for c in nx.enumerate_all_cliques(G) if len(c) == 3]
def tri_flux(a, tris):
    return np.array([a[i, j] + a[j, k] + a[k, i] for i, j, k in tris])
def grad_pot(N, rng):
    phi = rng.standard_normal(N)
    return (phi[:, None] - phi[None, :]) * (A != 0)
fl_cycle = tri_flux(a_cycle, triangles)
fl_grad = tri_flux(grad_pot(N, np.random.default_rng(5)), triangles)
out['G4_wilson_loops'] = dict(
    n_triangles=len(triangles),
    cycle_mean_abs_flux=round(float(np.abs(fl_cycle).mean()), 4),
    gradient_mean_abs_flux=round(float(np.abs(fl_grad).mean()), 6),
    gradient_is_zero=bool(np.abs(fl_grad).max() < 1e-9))
print(f"G4 Wilson loops: {len(triangles)} triangles, "
      f"cycle mean|flux|={np.abs(fl_cycle).mean():.3f}, "
      f"gradient mean|flux|={np.abs(fl_grad).max():.2e} (should be ~0)")

verdict = dict(
    global_U1=out['G1_global_U1']['passed'],
    not_local_gauge_bare=out['G2_local_no_connection']['changed'],
    peierls_gauge_invariant=out['G3_peierls_gauge_inv']['passed'],
    loop_flux_only_from_cycles=out['G4_wilson_loops']['gradient_is_zero'],
    HONEST_HEADLINE=(
        "Clockfield is a GLOBAL-U(1) matter theory (Kuramoto bilinear) that "
        "admits a U(1) lattice gauge CONNECTION via Peierls substitution; the "
        "gauge-invariant Wilson-loop flux is what lifts it GOE->GUE. It is NOT "
        "shown to be a LOCAL gauge theory with a dynamical self-generated "
        "connection -- that is the open question, not the result."))
out['verdict'] = verdict
print(json.dumps(verdict, indent=2))
json.dump(out, open('../results/mittari_results.json', 'w'), indent=1)
