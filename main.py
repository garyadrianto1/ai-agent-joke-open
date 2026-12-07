import os

ENTRY = """The deploy failed, so my agent read its own logs, blamed 'the previous session', and opened a ticket against itself."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
try:
    os.makedirs(out_dir, exist_ok=True)
    _probe_path = os.path.join(out_dir, ".write-probe")
    with open(_probe_path, "w", encoding="utf-8") as _probe:
        _probe.write("ok")
    try:
        os.remove(_probe_path)
    except OSError:
        pass
except OSError:
    out_dir = os.getcwd()
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
