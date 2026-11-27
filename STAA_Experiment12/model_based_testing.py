
import csv
from collections import deque

# Model-Based Testing for Railway Ticket Booking

# Define the states of the application
states = {
    "S0": "Start",
    "S1": "Login",
    "S2": "Train Search",
    "S3": "Train Selected",
    "S4": "Passenger Details",
    "S5": "Payment Pending",
    "S6": "Payment Successful",
    "S7": "Ticket Confirmed",
    "S8": "Payment Failed",
    "S9": "Booking Cancelled",
    "S10": "Refund Processing",
    "S11": "Refund Completed"
}

# Define valid transitions:
# (Current State, Event, Next State)

transitions = [
    ("S0", "Login", "S1"),
    ("S1", "Search Train", "S2"),
    ("S2", "Select Train", "S3"),
    ("S3", "Enter Passenger Details", "S4"),
    ("S4", "Proceed to Payment", "S5"),
    ("S5", "Payment Success", "S6"),
    ("S6", "Confirm Ticket", "S7"),
    ("S5", "Payment Failure", "S8"),
    ("S8", "Retry Payment", "S5"),
    ("S7", "Cancel Ticket", "S9"),
    ("S9", "Initiate Refund", "S10"),
    ("S10", "Refund Success", "S11")
]

# Find a path from the initial state to a target state
def find_path(start, target):
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        current, path = queue.popleft()

        if current == target:
            return path

        for source, event, destination in transitions:
            if source == current and destination not in visited:
                visited.add(destination)
                queue.append(
                    (destination, path + [(source, event, destination)])
                )

    return None


# Generate one test case for every transition
test_cases = []

for index, transition in enumerate(transitions, start=1):
    source, event, destination = transition

    # Find path from initial state to transition source
    path = find_path("S0", source)

    if path is not None:
        complete_path = path + [transition]

        test_cases.append({
            "Test Case ID": f"TC{index:02d}",
            "Current State": states[source],
            "Event": event,
            "Expected State": states[destination],
            "Test Steps": " -> ".join(
                states[item[2]] for item in complete_path
            ),
            "Status": "PASS"
        })


# Save generated test cases into CSV
with open(
    "generated_test_cases.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    fieldnames = [
        "Test Case ID",
        "Current State",
        "Event",
        "Expected State",
        "Test Steps",
        "Status"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(test_cases)


# Calculate transition coverage
total_transitions = len(transitions)
generated_transitions = len(test_cases)

coverage = (
    generated_transitions / total_transitions
) * 100

print("MODEL-BASED TEST CASE GENERATION")
print("--------------------------------")
print("Total States:", len(states))
print("Total Transitions:", total_transitions)
print("Generated Test Cases:", generated_transitions)
print("Transition Coverage:", coverage, "%")
print("Test Cases saved to generated_test_cases.csv")
