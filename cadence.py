from pointer import Display


def plateau(hz, pair=(1, 0)):
    """Hold a fictional voltage for one second at an integer sample rate."""
    if type(hz) is not int or not 1 <= hz <= 1000:
        raise ValueError("rate must be 1 to 1000 Hz")
    point = (160, 90)
    screen = Display()
    for _ in range(hz):
        point = screen.move(point, pair)
    return point


if __name__ == "__main__":
    for hz in (10, 20):
        print(hz, "Hz", plateau(hz))
