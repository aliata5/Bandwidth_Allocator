# Bandwidth Allocator

## Objective
The objective is to allocate a limited Internet bandwidth capacity among multiple users according to their priority weights while respecting each user's requested bandwidth.

## Methodology
The system accepts the total available bandwidth and, for every user, a name, requested bandwidth in Mbps, and a positive priority weight. It applies a priority-weighted allocation policy. When the available capacity is insufficient, the remaining bandwidth is divided in proportion to the priorities of users who have not yet received their requested amount. When a user reaches the requested amount, that user is capped and the remaining capacity is redistributed among the other active users.

## Implementation
The project is implemented in Python. The `allocate_bandwidth` function validates its inputs and returns the requested amount, priority, allocated amount, and unmet demand for every user. The command-line interface collects data interactively and displays the results.

## Experiments and Results
A sample experiment uses 50 Mbps total capacity:
- Student_Lab requests 30 Mbps with priority 3.
- Office requests 20 Mbps with priority 2.
- Guest requests 40 Mbps with priority 1.

The initial weighted shares are 25, 16.67, and 8.33 Mbps respectively. The available capacity is fully allocated, and no user's demand cap is exceeded. The exact computed values are stored in `results/sample_results.csv`.

## Analysis
The allocation is priority-sensitive: when users have equal demand headroom, a user with priority 3 receives three times the share of a user with priority 1. Demand caps prevent assigning more bandwidth than a user requested. If total demand is below capacity, only the demanded amount is allocated and some capacity remains unused.

## Complexity Analysis
Let n be the number of users. In each redistribution round, the algorithm scans the active users and computes weighted shares. In the worst case, at least one user is capped per round, giving O(n²) time overall. The output and working allocation structures require O(n) space.

## Conclusion
The project demonstrates a simple priority-weighted bandwidth allocation approach. It enforces the total capacity constraint and each user's demand limit, and it can be run interactively using standard Python.

## References
1. Python Software Foundation, *Python 3 Documentation*, https://docs.python.org/3/
