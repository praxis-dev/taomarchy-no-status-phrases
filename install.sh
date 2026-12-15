#!/bin/bash
# Installs the post-update hook, builds the panels and switches the bar to them.
set -euo pipefail
here="$(dirname "$(readlink -f "$0")")"
hook="$HOME/.config/omarchy/hooks/post-update.d/no-status-phrases"
mkdir -p "$(dirname "$hook")"
printf '#!/bin/bash\nexec %q\n' "$here/rebuild" >"$hook"
chmod +x "$hook"
"$here/rebuild"
prefix="${USER:-$(id -un)}"
cfg="$HOME/.config/omarchy/shell.json"
if grep -qE '"omarchy\.(power|network|bluetooth)"' "$cfg"; then
  cp "$cfg" "$cfg.bak.$(date +%s)"
  sed -i -E "s/\"omarchy\.(power|network|bluetooth)\"/\"$prefix.\1\"/" "$cfg"
fi
