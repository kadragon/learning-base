#!/usr/bin/env bash
set -euo pipefail

root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
deck="$root/presentations/sample"
mkdir -p "$root/tools" "$root/assets/fonts" "$deck"
cp "$(dirname "$0")/validate-presentations.sh" "$root/tools/"
touch "$root/assets/fonts/fonts.css" "$deck/sources.md" "$deck/local.png"
validator="$root/tools/validate-presentations.sh"

write_deck() {
  cat > "$deck/index.html" <<HTML
<html lang="en"><main data-slide><script>document.onkeydown = () => {}</script>
<$1
  $2="$3">$4
</main></html>
HTML
}

write_deck img src local.png ''
bash "$validator" >/dev/null

for asset in 'img src' 'script src </script>' 'link href'; do
  read -r tag attr closing <<< "$asset"
  write_deck "$tag" "$attr" https://example.invalid/file "$closing"
  if bash "$validator" > "$root/log" 2>&1 || ! grep -q 'loads a remote runtime asset' "$root/log"; then
    echo "Expected rejection of multiline <$tag> with remote $attr" >&2
    exit 1
  fi
done
