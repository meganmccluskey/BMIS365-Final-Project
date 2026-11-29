# Paws & Bubbles Pet Grooming Manager
# Simulates weekly appointment demand

import random


# Simulation settings
DAYS_OPEN = 5             # Number of days per week the business is open
MIN_REQUESTS = 1          # Minimum appointment per day
MAX_REQUESTS = 7          # Maximum appointment per day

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
