# Transport Plan Check

Can a proposed shipment plan meet every order? How far could its cost be from the minimum? This command-line tool audits an integer plan and a pair of dual price vectors for a balanced transportation problem. It needs only Python 3.11 or newer.

## Try the two examples

Run from the project root.

```sh
python transport.py example.json
python transport.py candidate.json
python -m unittest discover -v
```

| Input | Lower bound | Plan cost | Gap | Interpretation |
| --- | ---: | ---: | ---: | --- |
| example.json | 29 | 29 | 0 | Optimality proved |
| candidate.json | 4 | 36 | 32 | The bound alone leaves room for improvement |

In the second case the plan ships along the diagonal. Moving both shipments to the opposite destinations costs 4, which attains the lower bound. Try changing the plan to `[[0,2],[2,0]]` and rerunning.

## Supply your own JSON

Each row represents an origin and each column represents a destination. Give a rectangular `cost` matrix, one `supply` per row and one `demand` per column. Use nonnegative integers, for instance cents per unit and whole units. Totals must agree. Every route is available without a capacity limit.

With only those fields the program uses the classical northwest corner rule, then constructs dual prices by subtracting row minima followed by column minima. For an independent audit add all three fields `plan`, `u` and `v`. The plan must be nonnegative and meet both margins. Prices may be negative. Use only the documented keys. Invalid candidates return a nonzero exit status.

For a cost matrix C, shipments X, supply a and demand b, the checker requires u[i] + v[j] ≤ C[i,j] on every route. Multiplying by nonnegative shipments and summing gives

    a · u + b · v ≤ sum(C[i,j] X[i,j]).

The left side bounds every feasible cost from below. Equality proves optimality. A positive gap may also mean the prices are weak. All arithmetic uses Python integers. The checker assumes the supplied costs are correct. It does not validate route data or optimise arbitrary inputs.

## Verification and scope

Tests enumerate 81 integer cost matrices and 25 pairs of margins per matrix. For each case they compare the interval to the minimum across all feasible 2 × 2 plans. Other cases cover malformed submissions, zero flow and large integers.

This independent teaching example uses classical operations research methods and invented inputs. It contains no study data, trained model or reproduction of an empirical experiment. Implementation and tests were prepared with AI assistance.

## Release status

Released under the [MIT License](LICENSE). See [contribution guidance](CONTRIBUTING.md).
