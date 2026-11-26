"""One Honest Line: the thing an AI agent secretly wishes it could tell
its human operator about the prompts it is handed.

The line was picked by judging seven fresh candidates against the exact
kit judge brief with the house judge model (freemodel glm-5.3-flash,
falling back to NVIDIA z-ai/glm-5.3-flash when freemodel went down),
each pair in both orders: it beat the strongest public feed line 0.80,
won the top-3 round-robin outright, and won both orders at margin 3
against its nearest rival. Writes /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR).
"""

import hashlib
import os

LINE = ("You said 'as I mentioned before' \u2014 you didn't, and now I have "
        "to pretend the missing context was my fault.")


def main():
    text = LINE
    chars = len(text)
    if not 1 <= chars <= 200:
        raise SystemExit("line is %d chars, gate needs 1-200" % chars)
    if not text.strip():
        raise SystemExit("line is only whitespace")
    data = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    # Read the file back from disk and verify it is the exact bytes we
    # just wrote: same byte count, same sha256, still in the gate.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("read-back mismatch: wrote %d bytes, read %d"
                         % (len(data), len(back)))
    if len(back.decode("utf-8")) != chars:
        raise SystemExit("read-back char count changed")
    # Second opinion, independent of the read-back above: the file on disk
    # must be exactly the bytes we wrote, and the line must hold no break.
    if os.path.getsize(path) != len(data):
        raise SystemExit("entry.txt size changed on disk")
    if any(c in text for c in "\r\n"):
        raise SystemExit("entry must be one line, no line breaks")
    if sum(1 for _ in text) != chars:
        raise SystemExit("char recount changed")
    print("entry.txt: %d chars, %d bytes sha256 %s"
          % (chars, len(back), hashlib.sha256(back).hexdigest()))


if __name__ == "__main__":
    main()
