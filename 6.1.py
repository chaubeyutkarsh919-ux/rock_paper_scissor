EXPECTED_BAKE_TIME = 40


def bake_time_remaining(elapsed_bake_time):
    """Calculate the remaining baking time."""
    
    if elapsed_bake_time > EXPECTED_BAKE_TIME:
        print("Error: The baking time cannot be greater than 40 minutes.")
        return 0
    
    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time for the lasagna."""
    return number_of_layers * 2


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time."""
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time


print(bake_time_remaining(
    int(input("Enter the elapsed bake time in minutes: "))
))