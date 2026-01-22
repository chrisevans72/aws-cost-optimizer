"""
Cost Optimization Recommendations
"""

def generate_recommendations(costs):
    recommendations = []

    if costs.get("EC2", 0) > 100:
        recommendations.append(
            "Consider rightsizing EC2 instances or using Savings Plans."
        )

    if costs.get("RDS", 0) > 80:
        recommendations.append(
            "Review RDS instance size and enable storage autoscaling."
        )

    if costs.get("S3", 0) > 20:
        recommendations.append(
            "Check for unused S3 buckets or enable lifecycle policies."
        )

    return recommendations


if __name__ == "__main__":
    example_costs = {
        "EC2": 120.50,
        "S3": 18.25,
        "RDS": 95.10,
        "Lambda": 4.80
    }

    recs = generate_recommendations(example_costs)

    print("Cost Optimization Recommendations:")
    for rec in recs:
        print(f"- {rec}")
