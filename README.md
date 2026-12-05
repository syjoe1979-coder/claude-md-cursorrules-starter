> 🇰🇷 **한국어 사용자이신가요?** [한국어 안내 및 2주 런칭 특가 바로가기](#-한국어-안내)

# claude-code-starter: a ready-made AI coding setup for any repo

A minimal, copy-paste setup that makes **Claude Code** (and Cursor) cheaper and safer on an existing repo:

- **Stops token burn**: the agent no longer reads `node_modules/`, build output, lockfiles or logs.
- **Blocks secrets**: `.env`, keys and certificates can't be read, even if you ask the agent to open them.
- **Blocks destructive commands**: `rm -rf`, force pushes and `git reset --hard` are refused before they run.
- **Gives the agent your rules once**: a short `CLAUDE.md` it reads every session.

Setup takes about 3 minutes.

## What's in this repo

| File | What it does | Where it goes |
|---|---|---|
| `CLAUDE.md` | Project instructions the agent reads every session (stack, commands, folder map, never-do list) | Project root |
| `.claudeignore` | Paths the agent should never read (dependencies, builds, logs, secrets) | Project root |
| `.claude/settings.json` | Deny rules for secret files and risky commands, plus the guard hook | `.claude/` |
| `.claude/hooks/guard_dangerous_cmd.py` | Refuses dangerous shell commands before they run | `.claude/hooks/` |
| `scripts/secret_scan.py` | Pre-commit check for API keys and tokens | `scripts/` |

## Quick start (1 → 2 → 3)

```bash
# 1. Copy the files into your project root (keep the folder structure)
cp -r CLAUDE.md .claudeignore .claude scripts /path/to/your-project/

# 2. Turn on the safety nets (run inside your project root)
python .claude/hooks/guard_dangerous_cmd.py --selftest   # → ends with "selftest OK"
python scripts/secret_scan.py --install                  # → installs a git pre-commit hook

# 3. Restart Claude Code from the project root, then run /permissions
#    You should see Read(./.env) and Bash(rm -rf:*) in the Deny list.
```

On Windows, use `py` instead of `python` if `python` isn't found.

## Generic vs. tailored

This repo is a **generic** starting point. Your `CLAUDE.md` should list *your* commands and folders, and your
ignore file should match *your* stack (Next.js, FastAPI, monorepo…).

**Check what your repo is missing, free:** paste your folder and file names (no source code is uploaded) and
get a score, the top issues and what to fix first in about 15 seconds.

- 🇰🇷 [무료 진단 (한국어)](https://web-production-e6e1bf3c.up.railway.app/?utm_source=github&utm_campaign=lead_magnet&utm_content=readme_ko)
- 🌐 [Free audit (English)](https://web-production-e6e1bf3c.up.railway.app/en?utm_source=github&utm_campaign=lead_magnet&utm_content=readme_en)
- 📄 [Sample reports](https://web-production-e6e1bf3c.up.railway.app/samples?utm_source=github&utm_campaign=lead_magnet&utm_content=readme_samples)

If you want the tailored version, the audit page can generate a ZIP with a `CLAUDE.md`, ignore file and
permission settings built for your repo, plus a step-by-step `START_HERE.md`. *(Disclosure: I built that tool.)*

*(2-week launch promo: ~~$19~~ → **$10**)*

## FAQ

**Does this send my code anywhere?** No. These files run locally. The optional online audit only reads file
and folder names.

**I already have a `CLAUDE.md` / `settings.json`.** Don't overwrite them. Merge the missing sections, and
append to the `permissions.deny` and `hooks.PreToolUse` arrays.

**Does it work with Cursor?** Copy `.claudeignore` to `.cursorignore`. The permission rules and hooks are
specific to Claude Code.

## License

MIT. Use it, fork it, adapt it.

---

## 🇰🇷 한국어 안내

매번 새 프로젝트를 시작할 때마다 `CLAUDE.md`, `.cursorrules`, AI 코딩 에이전트 규칙을 처음부터 다시 작성하고 계신가요?

이 저장소는 무료 스타터 템플릿을 제공합니다. 내 프로젝트 스택에 딱 맞는 **맞춤형 AI 코딩 세팅 ZIP(바로 압축 해제 후 적용)**이 필요하다면 아래에서 1분 만에 무료 진단부터 받아보세요.

### 무료 진단 & 맞춤 세팅 생성
👉 **[내 프로젝트 AI 코딩 세팅 무료 진단하기](https://web-production-e6e1bf3c.up.railway.app/?utm_source=github&utm_campaign=lead_magnet&utm_content=readme_kr_bottom)**

* **포함 구성:** 프로젝트 구조 맞춤 `CLAUDE.md`, `.claudeignore`, `.claude/settings.json`(권한 설정), 보안 훅(위험 명령 차단), 3분 적용 가이드(`START_HERE.md`)
* **2주 런칭 특가:** 정가 ~~9,900원~~ → **4,900원 (50% OFF)** · 카드 / 애플페이 간편결제 지원
