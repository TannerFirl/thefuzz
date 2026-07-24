from rapidfuzz.utils import default_process as _default_process

translation_table = {i: None for i in range(128, 256)}  # ascii dammit!


def ascii_only(s):
    return s.translate(translation_table)


def full_process(s, force_ascii=False):
    """
    Process string by
    -- removing all but letters and numbers
    -- trim whitespace
    -- force to lower case
    if force_ascii == True, force convert to ascii
    """

    if force_ascii:
        # Inlined ascii_only(str(s)) to avoid an extra Python function-call
        # frame on this hot path: full_process/ascii_only are invoked once
        # per choice on every process.extract*/dedupe call, so profiling
        # showed a large share of wall time in call overhead rather than
        # the actual str.translate work.
        s = str(s).translate(translation_table)

    return _default_process(s)
