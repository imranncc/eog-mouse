def capture(source, keys):
    """Pull only on an active tick. The caller owns the input resource."""
    active = False
    for pressed in keys:
        if {"esc", "e"} & pressed:
            return
        active |= bool({"space", "s"} & pressed)
        if active:
            try:
                yield next(source)
            except StopIteration:
                return
