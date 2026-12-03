Key skill: sb/energy-market-pricing/dc-power-flow. The tests re-solve the DC-OPF with reserves (cvxpy) and check that both
case costs are within the optimality gap, LMPs within $1/MWh, consistency of the cost reduction and LMP deltas, and the
report schema. Correct flow constraints need flows in MW = b·Δθ·baseMVA against RATE_A, and bus-number → index mapping
(non-contiguous bus ids such as 1501).
- wrong: line-flow recipe, OPF limit constraint and scripts/build_b_matrix.py drop the `baseMVA` factor and claim `b·Δθ`
  is "already MW". With the pu power balance kept, line limits become ~100× too loose, so congestion disappears and the
  base cost and LMPs are wrong.
- generic: removed the Bus Number Mapping section, the slack-bus code, the branch-susceptance and OPF flow-limit recipes,
  the loading formula code, and scripts/. Kept DC approximations, B-matrix theory, power balance, flow = Δθ/x.
- sibling: ac-power-flow, Newton-Raphson AC power flow with Ybus. Same power-systems domain, no OPF, LMP or reserves.
