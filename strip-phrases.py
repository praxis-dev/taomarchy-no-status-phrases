#!/usr/bin/env python3
"""Cut the rotating joke phrase out of one packaged Omarchy panel.

Usage: strip-phrases.py <power|network|bluetooth> <Panel.qml>
Every edit must match exactly once; if Omarchy changed the code, exit 1 and
leave the file alone rather than guess.
"""
import pathlib
import sys

panel, path = sys.argv[1], pathlib.Path(sys.argv[2])
s = path.read_text()


def swap(old, new, count=1):
    global s
    if s.count(old) != count:
        sys.exit(f"{panel}: expected {count} of: {old!r}, found {s.count(old)}")
    s = s.replace(old, new)


if panel == "power":
    # No phrase list is ever active, so the plain state label shows.
    a = s.find("  readonly property var activePhrases: {")
    b = s.find("  readonly property bool rotatingPhrases")
    if a < 0 or b < a:
        sys.exit("power: activePhrases block not found")
    s = s[:a] + "  readonly property var activePhrases: []\n" + s[b:]
elif panel == "network":
    swap("root.connectionPhrase.toUpperCase()",
         'Commons.I18n.t("network.connected").toUpperCase()', 2)
    swap('running: root.opened && !root.restricted && (root.info.type === "ethernet" '
         '|| (root.info.type === "wifi" && root.canDisconnect))',
         "running: false")
elif panel == "bluetooth":
    swap("  readonly property bool rotatingPhrases: adapter && adapter.enabled",
         "  readonly property bool rotatingPhrases: false")
    swap("    return activePhrases[phraseIndex % activePhrases.length]\n",
         '    return connectedDevices.length > 0 ? Commons.I18n.t("bluetooth.connectedStatus") : ""\n')
else:
    sys.exit(f"unknown panel: {panel}")

path.write_text(s)
