
#!/usr/bin/python3
"""Test the rain function."""

rain = __import__('0-rain').rain

if __name__ == "__main__":
    walls = [0, 1, 0, 2, 0, 3, 0, 4]
    print(rain(walls))

    walls = [2, 0, 0, 4, 0, 0, 1, 0]
    print(rain(walls))

    print(rain([]))
    print(rain([1, 2, 3, 4]))
    print(rain([4, 0, 0, 4]))
