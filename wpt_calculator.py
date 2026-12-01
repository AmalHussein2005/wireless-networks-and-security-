import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


# ==========================================
# 1. WPT SYSTEM CONFIGURATION
# ==========================================

def get_user_input():

    print("\n====================================")
    print(" ADVANCED WPT ANALYSIS SYSTEM")
    print("====================================")

    while True:
        try:
            input_power = float(input("\nEnter Input Power (W): "))

            if input_power <= 0:
                print("Input power must be positive.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            min_distance = float(input("Enter minimum distance (cm): "))
            max_distance = float(input("Enter maximum distance (cm): "))
            step = float(input("Enter distance step (cm): "))

            if min_distance <= 0 or max_distance <= min_distance or step <= 0:
                print("Invalid distance range. Try again.")
                continue

            break

        except ValueError:
            print("Please enter valid numbers.")

    while True:
        try:
            required_efficiency = float(
                input("Enter required efficiency (%): ")
            )

            if not 0 < required_efficiency <= 100:
                print("Efficiency must be between 0 and 100.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    return input_power, min_distance, max_distance, step, required_efficiency


# ==========================================
# 2. MATHEMATICAL CALCULATIONS
# ==========================================

def calculate_efficiency(input_power, output_power):

    return (output_power / input_power) * 100


def calculate_power_loss(input_power, output_power):

    return input_power - output_power


# ==========================================
# 3. SCENARIO MODEL
# ==========================================

SCENARIOS = {
    "Ideal Alignment": 1.00,
    "Normal Alignment": 0.85,
    "Poor Alignment": 0.65
}


def calculate_output_power(input_power, distance):

    """
    Illustrative baseline distance model.
    Output power decreases as distance increases.

    The model is a simplified educational assumption,
    not an electromagnetic simulation.
    """

    return input_power * np.exp(-0.18 * (distance - 1))


def analyze_scenarios(input_power, distances):

    results = []

    for scenario, alignment_factor in SCENARIOS.items():

        for distance in distances:

            baseline_output = calculate_output_power(
                input_power, distance
            )

            output_power = baseline_output * alignment_factor

            efficiency = calculate_efficiency(
                input_power, output_power
            )

            power_loss = calculate_power_loss(
                input_power, output_power
            )

            results.append({
                "Scenario": scenario,
                "Distance (cm)": round(distance, 2),
                "Input Power (W)": input_power,
                "Output Power (W)": round(output_power, 3),
                "Efficiency (%)": round(efficiency, 2),
                "Power Loss (W)": round(power_loss, 3)
            })

    return pd.DataFrame(results)


# ==========================================
# 4. SMART RECOMMENDATION SYSTEM
# ==========================================

def generate_recommendations(data, required_efficiency):

    print("\n====================================")
    print(" SMART SYSTEM RECOMMENDATIONS")
    print("====================================")

    for scenario in SCENARIOS:

        scenario_data = data[
            data["Scenario"] == scenario
        ]

        valid_distances = scenario_data[
            scenario_data["Efficiency (%)"] >= required_efficiency
        ]

        print(f"\nScenario: {scenario}")

        if not valid_distances.empty:

            best_option = valid_distances.sort_values(
                by="Distance (cm)",
                ascending=False
            ).iloc[0]

            print(
                f"Maximum recommended distance: "
                f"{best_option['Distance (cm)']} cm"
            )

            print(
                f"Efficiency: {best_option['Efficiency (%)']}%"
            )

            print(
                f"Power Loss: {best_option['Power Loss (W)']} W"
            )

        else:

            print(
                "No tested distance meets the required efficiency."
            )

    # Best overall efficiency

    best_result = data.loc[
        data["Efficiency (%)"].idxmax()
    ]

    print("\nBest Overall Performance:")
    print(f"Scenario: {best_result['Scenario']}")
    print(f"Distance: {best_result['Distance (cm)']} cm")
    print(f"Efficiency: {best_result['Efficiency (%)']}%")


# ==========================================
# 5. GRAPHICAL ANALYSIS
# ==========================================

def plot_results(data):

    fig, axes = plt.subplots(1, 3, figsize=(19, 6))

    # Efficiency vs Distance

    for scenario in SCENARIOS:

        scenario_data = data[
            data["Scenario"] == scenario
        ]

        axes[0].plot(
            scenario_data["Distance (cm)"],
            scenario_data["Efficiency (%)"],
            marker="o",
            label=scenario
        )

    axes[0].set_title("Efficiency vs Distance")
    axes[0].set_xlabel("Distance (cm)")
    axes[0].set_ylabel("Efficiency (%)")
    axes[0].grid(True)
    axes[0].legend()

    # Power Loss vs Distance

    for scenario in SCENARIOS:

        scenario_data = data[
            data["Scenario"] == scenario
        ]

        axes[1].plot(
            scenario_data["Distance (cm)"],
            scenario_data["Power Loss (W)"],
            marker="o",
            label=scenario
        )

    axes[1].set_title("Power Loss vs Distance")
    axes[1].set_xlabel("Distance (cm)")
    axes[1].set_ylabel("Power Loss (W)")
    axes[1].grid(True)
    axes[1].legend()

    # Scenario Comparison

    average_efficiency = data.groupby(
        "Scenario"
    )["Efficiency (%)"].mean()

    axes[2].bar(
        average_efficiency.index,
        average_efficiency.values
    )

    axes[2].set_title("Average Efficiency Comparison")
    axes[2].set_xlabel("Scenario")
    axes[2].set_ylabel("Average Efficiency (%)")
    axes[2].tick_params(axis="x", rotation=20)
    axes[2].grid(axis="y")

    plt.suptitle(
        "Advanced Wireless Power Transfer Analysis",
        fontsize=15
    )

    plt.tight_layout()
    plt.show()


# ==========================================
# 6. CSV EXPORT
# ==========================================

def export_results(data):

    filename = "WPT_Analysis_Results.csv"

    data.to_csv(filename, index=False)

    print("\nResults successfully exported!")
    print(f"File: {filename}")


# ==========================================
# 7. MAIN PROGRAM
# ==========================================

def main():

    input_power, min_distance, max_distance, step, required_efficiency = (
        get_user_input()
    )

    distances = np.arange(
        min_distance,
        max_distance + step / 2,
        step
    )

    data = analyze_scenarios(
        input_power,
        distances
    )

    print("\n====================================")
    print(" ANALYSIS RESULTS")
    print("====================================")

    print(data.to_string(index=False))

    generate_recommendations(
        data,
        required_efficiency
    )

    export_results(data)

    plot_results(data)


if __name__ == "__main__":
    main()


