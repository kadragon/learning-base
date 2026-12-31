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

expect_remote_asset() {
  if bash "$validator" > "$root/log" 2>&1 || ! grep -Fq "$1 loads a remote runtime asset" "$root/log"; then
    echo "Expected rejection of $2 in $1" >&2
    cat "$root/log" >&2
    exit 1
  fi
}

write_deck img src local.png ''
touch "$deck/local.js"
echo '<script src = "local.js"></script>' > "$deck/practice.html"
bash "$validator" >/dev/null

for asset in 'img src' 'script src </script>' 'link href' 'audio src </audio>'; do
  read -r tag attr closing <<< "$asset"
  write_deck "$tag" "$attr" https://example.invalid/file "$closing"
  expect_remote_asset "$deck/index.html" "multiline <$tag> with remote $attr"
done

write_deck img src http://example.invalid/file ''
expect_remote_asset "$deck/index.html" "HTTP image"

write_deck img src local.png ''
for assignment in '=' ' = '; do
  printf '<script src%s"https://example.invalid/file"></script>\n' "$assignment" > "$deck/practice.html"
  expect_remote_asset "$deck/practice.html" "remote script with src$assignment"
done
