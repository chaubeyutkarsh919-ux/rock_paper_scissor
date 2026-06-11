# Lift System Design

## Overview
A basic lift management system for a 22-floor building with 4 independent lifts.

## Architecture

### 1. **Direction Enum**
- Represents lift movement: UP, DOWN, IDLE

### 2. **Lift Class**
Each lift is an independent entity with:
- **Current floor position** (1-22)
- **Direction** (UP, DOWN, IDLE)
- **Request queue** - set of floors to visit
- **Movement logic** - decides next floor using SCAN algorithm

#### Key Methods:
- `add_request(floor)` - Add a floor to lift's queue
- `move()` - Move one floor and handle arrivals
- `_get_next_floor()` - SCAN algorithm for optimal direction

### 3. **LiftSystem Class**
Coordinates multiple lifts:
- Manages 4 lift instances
- Handles user requests
- Assigns requests intelligently
- Runs simulation

#### Key Methods:
- `request_lift(from_floor, to_floor)` - User requests a lift
- `_find_best_lift()` - Smart lift assignment (prefers idle, then closest)
- `simulate_step()` - Execute one simulation step
- `run_simulation()` - Full simulation

## Algorithm: SCAN (Elevator Algorithm)

### How it Works:
1. Lifts continue in their current direction (UP/DOWN) until no more requests exist
2. At extremes or when no floors ahead, reverse direction
3. Always visits closest floor in current direction first

### Benefits:
- **Fair** - Every floor gets served in turn
- **Efficient** - Minimizes backtracking
- **Simple** - Easy to implement and understand

## Lift Assignment Logic

When a request comes in, the system:
1. **Prefers idle lifts** closest to the request floor
2. **Otherwise picks** the lift closest to request floor (even if busy)
3. Minimizes wait time and travel distance

## Usage Example

```python
from lift_system import LiftSystem

# Create system: 4 lifts, 22 floors
system = LiftSystem(num_lifts=4, total_floors=22)

# Request lifts
system.request_lift(5, 18)   # From floor 5 to 18
system.request_lift(12, 3)   # From floor 12 to 3

# Run simulation
system.run_simulation(steps=100)
```

## Output Explanation

Each simulation step shows:
- **Lift ID** - Which lift
- **Current Floor** - Where it is
- **Direction** - UP/DOWN/IDLE
- **Pending Requests** - Floors yet to visit

Doors open automatically when a lift reaches a requested floor.

## Design Characteristics

✅ **Modular** - Easy to extend with priorities, maintenance, etc.  
✅ **Fair** - SCAN algorithm prevents starvation  
✅ **Efficient** - Smart assignment reduces wait times  
✅ **Scalable** - Can handle any number of lifts/floors  

## Future Enhancements

- Add wait time tracking and statistics
- Implement priority levels (emergency, disabled access)
- Track energy consumption
- Add maintenance/service modes
- GUI visualization
- Real-world physics (acceleration, deceleration, door timings)
