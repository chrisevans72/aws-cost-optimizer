"""
Cost Analyzer
Fetches AWS cost data and provides a simple summary.

Note: This example uses mock data to avoid requiring AWS credentials.
"""

def get_monthly_costs():
    """
    Simulate monthly AWS service costs.
    """
    return {
        "EC2": 120.50,
        "S3": 18.25,
        "RDS": 95.10,
        "Lambda": 4.80
    }


def calculate_total_cost(costs):
    """
    Calculate total monthly cost.
    """
    return sum(costs.values())


if __name__ == "__main__":
    costs = get_monthly_costs()
    total = calculate_total_cost(costs)

    print("Monthly AWS Cost Breakdown:")
    for service, cost in costs.items():
        print(f"- {service}: ${cost:.2f}")

    print(f"\nTotal Monthly Cost: ${total:.2f}")
