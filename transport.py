"""Exact checks for balanced transportation problems with integer input."""
import json
import sys


def vector(values, size, signed=False):
    if len(values) != size or not size:
        raise ValueError("Wrong or empty dimension")
    if any(type(x) is not int or (not signed and x < 0) for x in values):
        raise ValueError("Expected integer entries within the permitted range")


def validate(cost, supply, demand):
    vector(supply, len(supply))
    vector(demand, len(demand))
    if sum(supply) != sum(demand) or len(cost) != len(supply):
        raise ValueError("Unbalanced totals or invalid cost dimensions")
    for row in cost:
        vector(row, len(demand))


def baseline(cost, supply, demand):
    """Northwest corner allocation and a row-then-column dual reduction."""
    validate(cost, supply, demand)
    left = demand.copy()
    plan = []
    for available in supply:
        row = []
        for j, need in enumerate(left):
            sent = min(available, need)
            row.append(sent)
            available -= sent
            left[j] -= sent
        plan.append(row)
    u = list(map(min, cost))
    v = [min(x - y for x, y in zip(col, u)) for col in zip(*cost)]
    return dict(plan=plan, u=u, v=v)


def check(cost, supply, demand, plan, u, v):
    """Reject infeasible submissions before evaluating the absolute cost gap."""
    validate(cost, supply, demand)
    vector(u, len(supply), signed=True)
    vector(v, len(demand), signed=True)
    if len(plan) != len(supply):
        raise ValueError("Wrong number of rows")
    for i, row in enumerate(plan):
        vector(row, len(demand))
        if sum(row) != supply[i]:
            raise ValueError(f"Supply mismatch at row {i}")
        for j, price in enumerate(cost[i]):
            if u[i] + v[j] > price:
                raise ValueError(f"Dual violation at ({i}, {j})")
    if list(map(sum, zip(*plan))) != demand:
        raise ValueError("Demand mismatch")
    upper = sum(x * c for row, costs in zip(plan, cost)
                for x, c in zip(row, costs))
    lower = sum(a * b for a, b in zip(supply + demand, u + v))
    return dict(lower=lower, upper=upper, gap=upper - lower,
                optimality_proved=upper == lower)


def solve(problem):
    data = dict(problem)
    if not {'plan', 'u', 'v'}.intersection(data):
        data.update(baseline(**data))
    result = check(**data)
    return {**data, **result}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as source:
            print(json.dumps(solve(json.load(source)), indent=2))
    except (ValueError, TypeError, OSError, IndexError, AttributeError) as error:
        sys.exit(f"Input error: {error}")
