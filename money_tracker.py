
# AI Financial Tracker
# Created: 2026

def calculate_finances(budget, costs):
    total = sum(costs)
    remaining = budget - total
    print(f"Status: ${remaining} left.")
    return remaining

# Example
calculate_finances(500, [50, 120, 80, 70])
