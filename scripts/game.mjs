import fs from 'node:fs';

const STATE_PATH = 'assets/game-state.json';
const README_PATH = 'README.md';
const REPO = process.env.GITHUB_REPOSITORY || 'Vishnu-vashishth/Vishnu-vashishth';
const ISSUE_TITLE = (process.env.ISSUE_TITLE || '').trim();
const ISSUE_USER = (process.env.ISSUE_USER || 'anonymous').replace(/[^a-zA-Z0-9-]/g, '');

const WIN_LINES = [
  [0, 1, 2], [3, 4, 5], [6, 7, 8],
  [0, 3, 6], [1, 4, 7], [2, 5, 8],
  [0, 4, 8], [2, 4, 6],
];

function checkWinner(board) {
  for (const [a, b, c] of WIN_LINES) {
    if (board[a] && board[a] === board[b] && board[a] === board[c]) {
      return board[a];
    }
  }
  return board.every(Boolean) ? 'draw' : null;
}

function pickBotMove(board) {
  const empty = board.map((v, i) => (v === null ? i : -1)).filter((i) => i !== -1);
  if (empty.length === 0) return -1;

  for (const idx of empty) {
    const copy = [...board];
    copy[idx] = 'O';
    if (checkWinner(copy) === 'O') return idx;
  }

  if (Math.random() < 0.75) {
    for (const idx of empty) {
      const copy = [...board];
      copy[idx] = 'X';
      if (checkWinner(copy) === 'X') return idx;
    }
  }

  if (board[4] === null && Math.random() < 0.7) return 4;
  return empty[Math.floor(Math.random() * empty.length)];
}

function cellMarkdown(val, idx, finished) {
  if (val === 'X') return '⚡';
  if (val === 'O') return '🟠';
  if (finished) return '⬛';
  const row = Math.floor(idx / 3) + 1;
  const col = (idx % 3) + 1;
  const title = encodeURIComponent(`game:move:${idx}`);
  const body = encodeURIComponent(`Click "Submit new issue" to deploy Antigravity (⚡) at row ${row}, col ${col}!`);
  return `[⬜](https://github.com/${REPO}/issues/new?title=${title}&body=${body})`;
}

function renderBoard(state) {
  const finished = state.status !== 'playing';
  const rows = [0, 3, 6].map((start) => {
    const cells = [0, 1, 2].map((offset) => cellMarkdown(state.board[start + offset], start + offset, finished));
    return `| ${cells.join(' | ')} |`;
  });

  const resetUrl = `https://github.com/${REPO}/issues/new?title=${encodeURIComponent('game:reset')}&body=${encodeURIComponent('Click "Submit new issue" to start a fresh Antigravity vs Claude round!')}`;
  const resetLink = finished ? ` · [**Play Again ↻**](${resetUrl})` : '';
  const { human, bot, draws } = state.scores;

  return [
    '<!-- GAME:START -->',
    '| | | |',
    '| :---: | :---: | :---: |',
    ...rows,
    '',
    `**Status:** ${state.lastMove}${resetLink} · **Score:** Antigravity \`${human}\` — \`${bot}\` Claude Bot (\`${draws}\` draws)`,
    '<!-- GAME:END -->',
  ].join('\n');
}

const state = JSON.parse(fs.readFileSync(STATE_PATH, 'utf8'));
let reply = '';

if (ISSUE_TITLE === 'game:reset') {
  state.board = Array(9).fill(null);
  state.status = 'playing';
  state.winner = null;
  state.lastMove = `Board reset by @${ISSUE_USER} — Antigravity (⚡) goes first!`;
  reply = `Fresh board started by @${ISSUE_USER}!`;
} else {
  const match = ISSUE_TITLE.match(/^game:move:([0-8])$/);
  if (!match) {
    reply = 'Invalid move command. Use the links on the profile README board.';
  } else if (state.status !== 'playing') {
    reply = 'This round already ended — click **Play Again** on the README!';
  } else {
    const idx = Number(match[1]);
    if (state.board[idx] !== null) {
      reply = `Square ${idx + 1} is already taken! Pick an empty square on the README.`;
    } else {
      state.board[idx] = 'X';
      let outcome = checkWinner(state.board);

      if (outcome === 'X') {
        state.status = 'won';
        state.winner = 'X';
        state.scores.human += 1;
        state.lastMove = `@${ISSUE_USER} (Antigravity ⚡) out-routed Claude Bot!`;
        reply = `Nice move, @${ISSUE_USER}! Antigravity (⚡) wins this round.`;
      } else if (outcome === 'draw') {
        state.status = 'draw';
        state.winner = 'draw';
        state.scores.draws += 1;
        state.lastMove = `Draw after @${ISSUE_USER}'s final move!`;
        reply = `Deadlock after your move, @${ISSUE_USER}!`;
      } else {
        const botIdx = pickBotMove(state.board);
        state.board[botIdx] = 'O';
        outcome = checkWinner(state.board);

        if (outcome === 'O') {
          state.status = 'lost';
          state.winner = 'O';
          state.scores.bot += 1;
          state.lastMove = `Claude Bot (🟠) outsmarted @${ISSUE_USER}!`;
          reply = `Claude Bot (🟠) countered at square ${botIdx + 1} and took the round!`;
        } else if (outcome === 'draw') {
          state.status = 'draw';
          state.winner = 'draw';
          state.scores.draws += 1;
          state.lastMove = `Draw! @${ISSUE_USER} (⚡) tied Claude Bot (🟠).`;
          reply = `Claude Bot took square ${botIdx + 1} — round ends in a draw!`;
        } else {
          state.lastMove = `@${ISSUE_USER} played ⚡ → Claude Bot countered 🟠`;
          reply = `Move recorded for @${ISSUE_USER}! Claude Bot countered at square ${botIdx + 1}. Refresh the README to see it!`;
        }
      }
    }
  }
}

fs.writeFileSync(STATE_PATH, JSON.stringify(state, null, 2) + '\n');

const readme = fs.readFileSync(README_PATH, 'utf8');
const updated = readme.replace(/<!-- GAME:START -->[\s\S]*?<!-- GAME:END -->/, renderBoard(state));
fs.writeFileSync(README_PATH, updated);

if (process.env.GITHUB_OUTPUT) {
  fs.appendFileSync(process.env.GITHUB_OUTPUT, `reply=${reply.replace(/\r?\n/g, ' ')}\n`);
}
