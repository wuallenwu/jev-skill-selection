---
name: ac-power-flow
description: "AC power flow analysis for power systems. Use when solving full nonlinear AC power flow with Newton-Raphson, building admittance (Ybus) matrices, computing bus voltage magnitudes and angles, reactive power, and line losses on transmission networks."
---

# AC Power Flow

AC power flow solves the full nonlinear power-balance equations, including resistance, reactive power and voltage
magnitudes. Use it when voltages or losses matter.

## Bus Types

| Type | Known | Unknown |
|---|---|---|
| PQ (load, type 1) | P, Q | |V|, θ |
| PV (generator, type 2) | P, |V| | Q, θ |
| Slack (type 3) | |V|, θ | P, Q |

## Admittance Matrix (Ybus)

```python
Y = np.zeros((n_bus, n_bus), dtype=complex)
for (f, t, r, x, b_sh) in lines:
    y = 1.0 / complex(r, x)
    Y[f, f] += y + 1j * b_sh / 2
    Y[t, t] += y + 1j * b_sh / 2
    Y[f, t] -= y
    Y[t, f] -= y
```

## Power Injections

```python
V = Vm * np.exp(1j * Va)
S = V * np.conj(Y @ V)      # complex injection at each bus (pu)
P, Q = S.real, S.imag
```

## Newton-Raphson

1. Start from a flat profile: |V| = 1.0 pu, θ = 0.
2. Compute mismatches ΔP (PV and PQ buses) and ΔQ (PQ buses).
3. Build the Jacobian `[[∂P/∂θ, ∂P/∂|V|], [∂Q/∂θ, ∂Q/∂|V|]]`.
4. Solve `J Δx = mismatch`, update θ and |V|.
5. Stop when `max |mismatch| < 1e-8` pu, usually 3–6 iterations.

```python
for it in range(20):
    mis = mismatch(Va, Vm)
    if np.max(np.abs(mis)) < 1e-8:
        break
    dx = np.linalg.solve(jacobian(Va, Vm), mis)
    Va[non_slack] += dx[:n_ns]
    Vm[pq] += dx[n_ns:]
```

## Line Flows and Losses

```python
I_ft = (V[f] - V[t]) * y + V[f] * 1j * b_sh / 2
S_ft = V[f] * np.conj(I_ft)
loss = S_ft + S_tf          # real part = active losses
```

## Tips
- Convergence failures usually mean an infeasible operating point or a bad PV voltage setpoint.
- Enforce generator Q limits by switching PV buses to PQ when a limit is hit, then re-solve.
- Compare against a DC solution to sanity-check angles.
