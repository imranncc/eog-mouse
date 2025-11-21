def capture(source, keys):
    """Pull only on an active tick. The caller owns the input resource."""
    active = False
    for pressed in keys:
        if not isinstance(pressed, (set, frozenset)) or not all(isinstance(k, str) for k in pressed):
            raise ValueError("use sets of key names")
        pressed = {"space" if k == " " else k.lower() for k in pressed}
        if not pressed <= {"s", "space", "e", "esc"}:
            raise ValueError("unknown control")
        if {"esc", "e"} & pressed:
            return
        active |= bool({"space", "s"} & pressed)
        if active:
            try:
                yield next(source)
            except StopIteration:
                return
