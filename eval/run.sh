#!/usr/bin/env bash
# エージェントに同じ課題でデッキを作らせ、書き出して点数を測る。
# 使い方: bash eval/run.sh <エージェント> <システム> [回の名前]
#   エージェント: codex | claude | gemini | custom（custom は AGENT_CMD に、$PROMPT_FILE を読むコマンドを書く）
#   システム:     eval/tasks/ にあるもの（kozu・mitsuzu・yohaku・hyoshiki・washoku・rakugaki）
# 例: bash eval/run.sh codex kozu
#     AGENT_CMD='my-agent --prompt-file "$PROMPT_FILE"' bash eval/run.sh custom mitsuzu
# 結果: eval/runs/<日時>-<エージェント>-<システム>/（deck/・render/・report.json・agent.log）と eval/runs/results.tsv
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
AGENT="${1:?エージェント（codex|claude|gemini|custom）}"
SYSTEM="${2:?システム（eval/tasks/ のファイル名）}"
TASK_FILE="$ROOT/eval/tasks/$SYSTEM.md"
[ -f "$TASK_FILE" ] || { echo "課題がない: $TASK_FILE" >&2; exit 2; }
NAME="${3:-$(date +%Y%m%d-%H%M%S)-$AGENT-$SYSTEM}"
RUN="$ROOT/eval/runs/$NAME"
OUT="$RUN/deck"
mkdir -p "$OUT"
PROMPT_FILE="$RUN/prompt.md"
OUT_REL="eval/runs/$NAME/deck"
python3 - "$ROOT/eval/prompt.md" "$TASK_FILE" "$OUT_REL" "$SYSTEM" > "$PROMPT_FILE" <<'PY'
import sys
t = open(sys.argv[1], encoding='utf-8').read()
t = t.replace('{{TASK}}', open(sys.argv[2], encoding='utf-8').read().strip())
t = t.replace('{{OUT}}', sys.argv[3]).replace('{{SYSTEM}}', sys.argv[4])
print(t)
PY
export PROMPT_FILE
cd "$ROOT"
BEFORE="$(git status --porcelain -- . ':!eval/runs' | sha256sum)"
START=$(date +%s)
case "$AGENT" in
  codex)  codex exec --sandbox workspace-write --skip-git-repo-check "$(cat "$PROMPT_FILE")" > "$RUN/agent.log" 2>&1 || true ;;
  claude) claude -p "$(cat "$PROMPT_FILE")" --permission-mode acceptEdits > "$RUN/agent.log" 2>&1 || true ;;
  gemini) gemini --yolo -p "$(cat "$PROMPT_FILE")" > "$RUN/agent.log" 2>&1 || true ;;
  custom) : "${AGENT_CMD:?AGENT_CMD を設定する}"; bash -c "$AGENT_CMD" > "$RUN/agent.log" 2>&1 || true ;;
  *) echo "知らないエージェント: $AGENT" >&2; exit 2 ;;
esac
SECS=$(( $(date +%s) - START ))
AFTER="$(git status --porcelain -- . ':!eval/runs' | sha256sum)"
TOUCHED=no; [ "$BEFORE" = "$AFTER" ] || TOUCHED=yes

# 書き出しと採点はエージェントの外で、同じ道具で行う
if [ -f "$OUT/deck.json" ] || [ -d "$OUT/slides" ]; then
  node scripts/render-deck.mjs "$OUT" "$RUN/render" --system "$SYSTEM" | tee "$RUN/render.log" || true
  cp "$RUN/render/report.json" "$RUN/report.json" 2>/dev/null || true
else
  echo "デッキができていない: $OUT" | tee "$RUN/render.log"
fi
python3 - "$RUN" "$AGENT" "$SYSTEM" "$SECS" "$TOUCHED" "$(git rev-parse --short HEAD)" <<'PY'
import json, os, sys
run, agent, system, secs, touched, head = sys.argv[1:]
p = os.path.join(run, 'report.json')
r = json.load(open(p)) if os.path.exists(p) else {}
s = r.get('score', {})
keys = ['大きさ', '文字24px以上', 'スライドの中', 'コントラスト', '重なりなし', 'システムの色', '書体', '合計']
row = [os.path.basename(run), agent, system, head, str(len(r.get('slides', []))), secs, touched] + [str(s.get(k, '')) for k in keys]
tsv = os.path.join(os.path.dirname(run), 'results.tsv')
new = not os.path.exists(tsv)
with open(tsv, 'a', encoding='utf-8') as f:
    if new:
        f.write('\t'.join(['回', 'エージェント', 'システム', 'コミット', '枚数', '秒', 'ほかのファイルを変えた'] + keys) + '\n')
    f.write('\t'.join(row) + '\n')
print('\t'.join(row))
PY
echo "結果: $RUN（PNG は render/、点数は report.json）"
