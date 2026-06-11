"""
A lift system design with 4 lifts and 22 floors.
Includes lift management, floor requests, and movement logic.
"""

from enum import Enum
from collections import deque
from typing import List, Set


class Direction(Enum):
    """Lift movement direction."""
    UP = 1
    DOWN = -1
    IDLE = 0


class Lift:
    """Represents a single lift in the building."""

    def __init__(self, lift_id: int, total_floors: int):
        self.lift_id = lift_id
        self.current_floor = 1
        self.direction = Direction.IDLE
        self.total_floors = total_floors
        self.requested_floors: Set[int] = set()
        self.is_moving = False

    def add_request(self, floor: int) -> bool:
        """Add a floor request to this lift's queue."""
        if 1 <= floor <= self.total_floors and floor not in self.requested_floors:
            self.requested_floors.add(floor)
            return True
        return False

    def move(self) -> bool:
        """
        Move the lift to the next floor based on requests.
        Returns True if lift moved, False if idle.
        """
        if not self.requested_floors:
            self.direction = Direction.IDLE
            self.is_moving = False
            return False

        # Determine next floor to visit
        next_floor = self._get_next_floor()

        # Move toward the next floor
        if next_floor > self.current_floor:
            self.direction = Direction.UP
            self.current_floor += 1
        elif next_floor < self.current_floor:
            self.direction = Direction.DOWN
            self.current_floor -= 1

        # Check if reached requested floor
        if self.current_floor in self.requested_floors:
            self.requested_floors.remove(self.current_floor)
            print(f"Lift {self.lift_id}: Opened doors at Floor {self.current_floor}")

        self.is_moving = len(self.requested_floors) > 0
        return True

    def _get_next_floor(self) -> int:
        """
        Get the next floor to visit using SCAN algorithm.
        Lifts continue in current direction until no more requests,
        then reverse direction.
        """
        if self.direction == Direction.IDLE:
            return min(self.requested_floors)

        # Collect floors in current direction
        floors_in_direction = [
            f for f in self.requested_floors
            if (self.direction == Direction.UP and f > self.current_floor) or
               (self.direction == Direction.DOWN and f < self.current_floor)
        ]

        if floors_in_direction:
            if self.direction == Direction.UP:
                return min(floors_in_direction)
            else:
                return max(floors_in_direction)

        # No more floors in current direction, reverse
        self.direction = Direction.UP if self.direction == Direction.DOWN else Direction.DOWN
        if self.direction == Direction.UP:
            return min(self.requested_floors)
        else:
            return max(self.requested_floors)

    def status(self) -> str:
        """Return current status of the lift."""
        return (f"Lift {self.lift_id} | Floor: {self.current_floor} | "
                f"Direction: {self.direction.name} | "
                f"Pending Requests: {sorted(self.requested_floors)}")


class LiftSystem:
    """Manages multiple lifts in the building."""

    def __init__(self, num_lifts: int, total_floors: int):
        self.num_lifts = num_lifts
        self.total_floors = total_floors
        self.lifts: List[Lift] = [Lift(i + 1, total_floors) for i in range(num_lifts)]
        self.request_queue = deque()
        self.time_step = 0

    def request_lift(self, from_floor: int, to_floor: int) -> bool:
        """
        Request a lift from one floor to another.
        Intelligently assigns to the nearest available lift.
        """
        if not (1 <= from_floor <= self.total_floors and 1 <= to_floor <= self.total_floors):
            print(f"Invalid floors. Building has {self.total_floors} floors.")
            return False

        if from_floor == to_floor:
            print("Source and destination floors are the same.")
            return False

        # Find the best lift (closest to from_floor or idle)
        best_lift = self._find_best_lift(from_floor)

        if best_lift:
            best_lift.add_request(from_floor)
            best_lift.add_request(to_floor)
            print(f"Assigned request (Floor {from_floor} → {to_floor}) to Lift {best_lift.lift_id}")
            return True

        return False

    def _find_best_lift(self, from_floor: int) -> Lift:
        """Find the best lift for the request using distance heuristic."""
        # Prioritize idle lifts
        idle_lifts = [l for l in self.lifts if l.direction == Direction.IDLE]
        if idle_lifts:
            return min(idle_lifts, key=lambda l: abs(l.current_floor - from_floor))

        # Otherwise, find lift closest to the requested floor
        return min(self.lifts, key=lambda l: abs(l.current_floor - from_floor))

    def simulate_step(self):
        """Execute one step of simulation (all lifts move)."""
        self.time_step += 1
        print(f"\n--- Time Step {self.time_step} ---")

        for lift in self.lifts:
            lift.move()

        self.print_status()

    def print_status(self):
        """Print status of all lifts."""
        for lift in self.lifts:
            print(f"  {lift.status()}")

    def run_simulation(self, steps: int = 50):
        """Run the simulation for a given number of steps."""
        print(f"\n{'='*60}")
        print(f"Lift System Simulation: {self.num_lifts} Lifts, {self.total_floors} Floors")
        print(f"{'='*60}\n")

        for _ in range(steps):
            self.simulate_step()

            # Stop if all lifts are idle
            if all(not lift.is_moving for lift in self.lifts):
                print("\nAll lifts idle. Simulation complete.")
                break


# Example Usage
if __name__ == "__main__":
    # Create a lift system with 4 lifts and 22 floors
    system = LiftSystem(num_lifts=4, total_floors=22)

    # Simulate some lift requests
    print("\n--- Processing Requests ---\n")
    system.request_lift(5, 18)
    system.request_lift(12, 3)
    system.request_lift(1, 22)
    system.request_lift(10, 15)
    system.request_lift(20, 8)

    # Run the simulation
    system.run_simulation(steps=100)
