# 会话记录镜像

本目录是 DSH 会话日志的**只读快照**，用于在其他电脑上查看/恢复这段研究历史。

- 来源：`~/.dsh/sessions/--Users-ritchie-dev-ai-claude-code-ai-research--/`
- 内容：17 个会话，每个 `session-<id>/session.v4.jsonl.zstd`（zstd 压缩的 JSONL，未改动原字节）
- 快照时间：2026-12-12

## 直接读

```bash
zstd -dc sessions/session-*/session.v4.jsonl.zstd | less
```

每行一个事件；`"type":"agent/inbox/spliced"` 里的 `role=user` 文本是用户消息。

## 在另一台电脑恢复成可用的 DSH 会话

DSH 按**工作目录的绝对路径**编码会话目录（`/` 换成 `-`，首尾各加 `--`）。
所以恢复后能读到、能续聊的前提是：两台机器上本仓库的克隆路径相同，
或者先跑下面的脚本，让它按当前克隆路径自动算目录名：

```bash
./sessions/restore.sh
```

脚本只做一件事：把 `sessions/session-*` 复制到 `~/.dsh/sessions/<当前cwd编码>/`。
复制完重启 DSH，会话列表里就会出现这些记录。

> 若克隆路径与原机器不同（不是 `/Users/ritchie/dev/ai/claude-code/ai-research`），
> 会话里记录的 `cwd` 仍是旧路径，续聊时注意工作目录是否正确。

## 注意

- 仓库是公开的，这些日志包含会话原文（含命令输出、本地路径）。
- 只是快照：之后的新会话不会自动更新到这里，需要重新复制。
