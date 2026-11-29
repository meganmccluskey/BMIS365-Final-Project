# Simulates weekly appointment demand

import random
import matplotlib.pyplot as plt


# Simulation 
DAYS_OPEN = 5             # Number of days the business is open each week
MIN_REQUESTS = 1          # Minimum appointment requests per day
MAX_REQUESTS = 7          # Maximum appointment requests per day
TRIALS = 1000             # Number of weeks to simulate


# Simulates one week of appointment requests
def simulate_week(weekly_capacity):
    total_requests = 0

    for day in range(DAYS_OPEN):
        requests = random.randint(MIN_REQUESTS, MAX_REQUESTS)
        total_requests = total_requests + requests

    if total_requests > weekly_capacity:
        unscheduled_requests = total_requests - weekly_capacity
    else:
        unscheduled_requests = 0

    return unscheduled_requests


# Calculates average unscheduled requests
def average_unscheduled_requests(weekly_capacity, trials):
    total = 0

    for trial in range(trials):
        total = total + simulate_week(weekly_capacity)

    average = total / trials

    return average


# Compares different appointment capacities
def run_simulation():
    options = [10, 15, 20, 25]
    results = []

    print("\n===== PAWS & BUBBLES SIMULATION =====")
    print("Simulating", TRIALS, "weeks for each appointment capacity...")
    print()
    print("Weekly Slots    Avg. Unscheduled Requests")

    for capacity in options:
        average = average_unscheduled_requests(capacity, TRIALS)
        results.append(average)

        print(capacity, "             ", average)

    # Finds the smallest capacity with fewer than one unscheduled request per week on average
    recommended = 0

    for i in range(len(options)):
        if results[i] < 1 and recommended == 0:
            recommended = options[i]

    if recommended == 0:
        print("\nNone of the options met the goal.")
        print("Consider testing more appointment slots.")

    else:
        print("\nRecommendation:")
        print("Offer", recommended, "appointment slots per week.")
        print("This is the smallest option averaging fewer")
        print("than one unscheduled request per week.")

    # Creates a chart of the simulation results
    plt.figure()
    plt.bar(options, results)

    plt.title("Weekly Unscheduled Appointment Requests")
    plt.xlabel("Weekly Appointment Slots")
    plt.ylabel("Average Unscheduled Requests")

    plt.savefig("simulation_results.png")
    plt.show()
