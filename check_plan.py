"""Independent check of the HarborView Solver model using Python 3."""
from itertools import combinations

# Each action targets a distinct recorded reason for leaving.
# Values are dollars, staff hours and historical exits.
actions = {
    "Internal vacancies and promotion criteria": (2000, 12, 17),
    "Transfers and cross-training": (4000, 14, 6),
    "Team review": (1500, 12, 14),
    "Predictable schedules": (1000, 10, 6),
    "Retention payments": (15000, 4, 11),
}
plans = []
for size in range(len(actions) + 1):
    for selected in combinations(actions, size):
        # Stay interviews and lost-order review are mandatory.
        cost, hours, exits = 4000, 24, 0
        for action in selected:
            dollars, time, count = actions[action]
            cost += dollars
            hours += time
            exits += count
        if cost <= 18000 and hours <= 60:
            avoided = 6.99 * exits / 75 * 0.30
            plans.append((avoided, cost, hours, selected))

avoided, cost, hours, selected = max(plans, key=lambda plan: plan[0])
print("Alongside stay interviews and lost-order review, choose:")
print(*selected, sep="\n")
print(f"${cost:,}, {hours} hours, {avoided:.2f} expected exits avoided if effective")
for recovery in (14100, 0):
    threshold = cost / (avoided * 14988 + recovery)
    print(f"Break-even success probability with ${recovery:,} profit recovered: {threshold:.1%}")
