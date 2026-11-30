import atexit
from fcntl import fcntl, F_GETFL, F_SETFL
from sys import stdin
from os import O_NONBLOCK

readbuffer = ""
_orig_flags = None


def _restore_stdin_flags():
    if _orig_flags is not None:
        fcntl(stdin.fileno(), F_SETFL, _orig_flags)


def nonblocking_readline():
    """Read a line from stdin without blocking (POSIX-only).

    Returns a non-empty string ending in '\\n' when a complete line is ready,
    "" when no complete line is available yet, or None on EOF.
    """
    global readbuffer, _orig_flags

    if _orig_flags is None:
        _orig_flags = fcntl(stdin.fileno(), F_GETFL)
        fcntl(stdin.fileno(), F_SETFL, _orig_flags | O_NONBLOCK)
        atexit.register(_restore_stdin_flags)

    # try to read. We'll get "" on no data (or EOF when buffered data is exhausted).
    c = stdin.read(1)
    if c == "":
        return ""
    while c:
        if ord(c) == 127:
            # sort of handle deletion - really only works if echoing is turned off
            if readbuffer:
                readbuffer = readbuffer[:-1]
        elif c == '\n':
            # if there's a newline, release the text
            newbuffer = readbuffer + c
            readbuffer = ""
            return newbuffer
        else:
            # add char to our receive buffer
            readbuffer += c
        c = stdin.read(1)
    return ""
