
#!/usr/bin/python3
'''Calculate the amount of rainwater retained between walls.'''


def rain(walls):
    """Calculate how much rainwater can be trapped between walls.

    Args:
        walls: A list of non-negative integers representing wall heights.

    Returns:
        The total amount of trapped rainwater.
    """
    if not walls:
        return 0

    size = len(walls)

    left_max = [0] * size
    right_max = [0] * size

    # Find the maximum wall height from the left.
    left_max[0] = walls[0]

    for i in range(1, size):
        left_max[i] = max(left_max[i - 1], walls[i])

    # Find the maximum wall height from the right.
    right_max[size - 1] = walls[size - 1]

    for i in range(size - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], walls[i])

    # Calculate the total trapped water.
    total_water = 0

    for i in range(size):
        water = min(left_max[i], right_max[i]) - walls[i]
        total_water += water

    return total_water
