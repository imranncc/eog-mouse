"""Horizontal first. Positive screen Y points down."""


def legacy_pair(ai0, ai1):
    return tuple(-5 * int(max(-4, min(4, v))) for v in (ai0, ai1))
