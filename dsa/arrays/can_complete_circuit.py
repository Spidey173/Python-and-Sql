"""
Gas Station
===========
LeetCode #134 | Difficulty: Medium

There are `n` gas stations along a circular route. Determine the starting
station index to complete the circuit, or return -1 if impossible.

Approach: Greedy — track total surplus and current tank.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def canCompleteCircuit(self, gas, cost):
    total_gas = 0
    total_cost = 0
    tank = 0
    start = 0

    for i in range(len(gas)):
        total_gas += gas[i]
        total_cost += cost[i]
        tank += gas[i] - cost[i]

        if tank < 0:
            start = i + 1
            tank = 0

    if total_gas < total_cost:
        return -1
    return start
