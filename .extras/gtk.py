"""Opt in to Prism GTK colors. Never invoked by the Omarchy installer."""
import argparse
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

home = Path.home()
config = home / ".config"
active = home / ".local/state/omarchy/current/theme"
fallback = b"/* Prism GTK fallback. No colors for other Omarchy themes. */\n"


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    replacement = Path(tmp.name)
    try:
        if path.exists():
            replacement.chmod(path.stat().st_mode & 0o777)
        replacement.replace(path)
    finally:
        replacement.unlink(missing_ok=True)


def plan(version, enable):
    name = f"prism-gtk{version}.css"
    source = active / name
    template = config / "omarchy/themed" / (name + ".tpl")
    gtk = Path(os.environ.get("XDG_CONFIG_HOME") or config) / f"gtk-{version}.0/gtk.css"
    for path in (gtk, template):
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise SystemExit(f"Please manage this linked or non-regular file manually: {path}")
    # Omarchy uses a theme's own file first. Other themes get an empty
    # stylesheet so the import stays valid, even after uninstalling Prism.
    line = f'@import url("{source.as_uri()}"); /* Omarchy Prism */\n'.encode()
    original = gtk.read_bytes() if gtk.exists() else b""
    if enable:
        if not source.is_file() or source.read_bytes() == fallback:
            raise SystemExit("Apply the updated Prism theme before enabling GTK colors.")
        if template.exists() and template.read_bytes() != fallback:
            raise SystemExit(f"Existing template left alone: {template}")
        if not template.exists():
            yield template, fallback
        if line not in original:
            yield gtk, line + original
    else:
        if line in original:
            yield gtk, original.replace(line, b"", 1)
        if template.exists() and template.read_bytes() == fallback:
            yield template, None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["enable", "disable"])
    args = parser.parse_args()
    # Check both versions before making the first change.
    changes = [change for v in (3, 4) for change in plan(v, args.action == "enable")]
    for path, content in changes:
        if content is None:
            path.unlink()
        else:
            write(path, content)
    print("Restart open GTK applications to reload their colors.")
