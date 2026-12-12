#!/bin/sh
# 把本目录的会话快照恢复到当前用户的 DSH 会话目录。
# 用法：在仓库任意位置执行 ./sessions/restore.sh
set -eu

here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/.." && pwd)

# DSH 的目录编码：/a/b/c -> --a-b-c--
proj="--$(printf '%s' "$root" | sed 's#^/##; s#/#-#g')--"
dest="$HOME/.dsh/sessions/$proj"

mkdir -p "$dest"
count=0
for d in "$here"/session-*; do
  [ -d "$d" ] || continue
  cp -Rn "$d" "$dest/" 2>/dev/null || cp -R "$d" "$dest/"
  count=$((count + 1))
done

printf '已复制 %s 个会话到 %s\n' "$count" "$dest"
printf '重启 DSH 后即可在会话列表中看到。\n'
