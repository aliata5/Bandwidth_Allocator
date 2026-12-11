"""Priority-weighted bandwidth allocation.

Each user's requested bandwidth is a maximum cap. Remaining bandwidth is
shared proportionally to priority weights, iteratively respecting those caps.
"""
from dataclasses import dataclass
from typing import List


@dataclass
class User:
    name: str
    requested_mbps: float
    priority: float


def allocate_bandwidth(total_mbps: float, users: List[User]) -> List[dict]:
    """Return per-user allocations without exceeding demand or total capacity."""
    if total_mbps < 0:
        raise ValueError("Total bandwidth cannot be negative.")
    if any(u.requested_mbps < 0 for u in users):
        raise ValueError("Requested bandwidth cannot be negative.")
    if any(u.priority <= 0 for u in users):
        raise ValueError("Priority must be greater than zero.")

    allocations = {u.name: 0.0 for u in users}
    remaining = float(total_mbps)
    active = [u for u in users if u.requested_mbps > 0]

    # Water-filling by priority: allocate proportional shares, cap at demand,
    # then redistribute any freed capacity among users still below their caps.
    while active and remaining > 1e-10:
        weight_sum = sum(u.priority for u in active)
        proposed = {u.name: remaining * u.priority / weight_sum for u in active}
        capped = [u for u in active
                  if allocations[u.name] + proposed[u.name] >= u.requested_mbps - 1e-10]

        if not capped:
            for u in active:
                allocations[u.name] += proposed[u.name]
            remaining = 0.0
            break

        for u in capped:
            need = max(0.0, u.requested_mbps - allocations[u.name])
            allocations[u.name] += need
            remaining -= need
        capped_names = {u.name for u in capped}
        active = [u for u in active if u.name not in capped_names]

    return [
        {
            "user": u.name,
            "requested_mbps": round(u.requested_mbps, 4),
            "priority": u.priority,
            "allocated_mbps": round(allocations[u.name], 4),
            "unmet_mbps": round(max(0.0, u.requested_mbps - allocations[u.name]), 4),
        }
        for u in users
    ]


def main():
    print("=== Bandwidth Allocator ===")
    total = float(input("Enter total available bandwidth (Mbps): "))
    count = int(input("Enter number of users: "))
    users = []
    for i in range(count):
        print(f"\nUser {i + 1}")
        name = input("Name: ").strip() or f"User{i + 1}"
        demand = float(input("Requested bandwidth (Mbps): "))
        priority = float(input("Priority (positive number; higher = more weight): "))
        users.append(User(name, demand, priority))

    results = allocate_bandwidth(total, users)
    print("\nAllocation results:")
    print(f"{'User':<16}{'Requested':>12}{'Priority':>10}{'Allocated':>12}{'Unmet':>10}")
    for r in results:
        print(f"{r['user']:<16}{r['requested_mbps']:>12.2f}{r['priority']:>10.2f}"
              f"{r['allocated_mbps']:>12.2f}{r['unmet_mbps']:>10.2f}")
    print(f"\nTotal allocated: {sum(r['allocated_mbps'] for r in results):.2f} Mbps")
    print("Note: allocations never exceed user demand or total available bandwidth.")


if __name__ == "__main__":
    main()
