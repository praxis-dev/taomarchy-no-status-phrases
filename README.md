# No status phrases

Omarchy's power, network and Bluetooth panels show a rotating joke phrase
under the title ("Inhaling kilowatts", "Wiring bits"). Omarchy has no setting
for it. This tweak replaces the three panels with copies that show the plain
state instead:

| Panel | Shows now |
|-------|-----------|
| Power | Charging / On battery / Fully charged |
| Network | Connected |
| Bluetooth | Connected when a device is connected, otherwise nothing |

## How it works

The copies are not stored here. `rebuild` makes them from the panels packaged
with Omarchy: it copies each one to `~/.config/omarchy/plugins/<user>.<panel>`
and `strip-phrases.py` cuts the phrase rotation out of `Panel.qml`. A
post-update hook runs `rebuild` at the end of every `omarchy update`, so the
copies always carry the current Omarchy code.

If an update changes the lines the script cuts, the rebuild of that panel
fails with a desktop notification and its previous copy stays in use. Fix the
matching edit in `strip-phrases.py` and run `./rebuild`.

## Install

```
git clone https://github.com/praxis-dev/taomarchy-no-status-phrases ~/.local/share/taomarchy-no-status-phrases
cd ~/.local/share/taomarchy-no-status-phrases
./install.sh
```

It installs the hook (`~/.config/omarchy/hooks/post-update.d/no-status-phrases`),
builds the three panels and switches `~/.config/omarchy/shell.json` from
`omarchy.power`, `omarchy.network`, `omarchy.bluetooth` to the copies.

## Remove

Put the `omarchy.*` ids back in `shell.json`, delete the hook and the three
`<user>.*` folders in `~/.config/omarchy/plugins`.

## Not covered

The Dropbox and Tailscale panels have the same kind of phrases. They are not
handled.
