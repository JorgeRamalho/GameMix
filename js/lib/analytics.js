/**
 * Métricas locais (LGPD-friendly): só no navegador, sem rede.
 */

const STORE_KEY = "gamemix-analytics-v1";
const PREFS_KEY = "gamemix-prefs-v1";

export function analyticsEnabled() {
  try {
    const prefs = JSON.parse(localStorage.getItem(PREFS_KEY) || "{}");
    return prefs.analytics !== false;
  } catch {
    return true;
  }
}

function loadStore() {
  try {
    const raw = localStorage.getItem(STORE_KEY);
    if (!raw) return { sessions: [], events: [], startedAt: null };
    return JSON.parse(raw);
  } catch {
    return { sessions: [], events: [], startedAt: null };
  }
}

function saveStore(data) {
  if (!analyticsEnabled()) return;
  try {
    localStorage.setItem(STORE_KEY, JSON.stringify(data));
  } catch {
    /* quota ou modo privado */
  }
}

function pushEvent(type, payload = {}) {
  if (!analyticsEnabled() || document.documentElement.dataset.e2e) return;
  const store = loadStore();
  store.events.push({
    type,
    at: Date.now(),
    ...payload,
  });
  if (store.events.length > 2000) store.events = store.events.slice(-1500);
  saveStore(store);
}

export function beginSession() {
  if (!analyticsEnabled() || document.documentElement.dataset.e2e) return;
  const store = loadStore();
  const id = `s-${Date.now()}`;
  store.startedAt = Date.now();
  store.sessions.push({ id, startedAt: Date.now(), endedAt: null });
  if (store.sessions.length > 120) store.sessions = store.sessions.slice(-80);
  saveStore(store);
  pushEvent("session_start", { sessionId: id });
}

export function trackGameStart(gameId) {
  pushEvent("game_start", { gameId });
}

export function trackPhaseComplete(gameId, phaseIndex) {
  pushEvent("phase_complete", { gameId, phaseIndex });
}

export function trackGameWin(gameId) {
  pushEvent("game_win", { gameId });
}

export function trackGameExit(gameId) {
  if (!gameId) return;
  pushEvent("game_exit", { gameId });
}

export function getAnalyticsSummary() {
  const store = loadStore();
  const byGame = {};
  let wins = 0;
  let starts = 0;
  for (const ev of store.events) {
    if (ev.type === "game_start") {
      starts += 1;
      byGame[ev.gameId] = byGame[ev.gameId] || { starts: 0, wins: 0, phases: 0 };
      byGame[ev.gameId].starts += 1;
    }
    if (ev.type === "game_win") {
      wins += 1;
      byGame[ev.gameId] = byGame[ev.gameId] || { starts: 0, wins: 0, phases: 0 };
      byGame[ev.gameId].wins += 1;
    }
    if (ev.type === "phase_complete") {
      byGame[ev.gameId] = byGame[ev.gameId] || { starts: 0, wins: 0, phases: 0 };
      byGame[ev.gameId].phases += 1;
    }
  }
  const sessionMs =
    store.startedAt && store.events.length
      ? Date.now() - store.startedAt
      : 0;
  return {
    totalEvents: store.events.length,
    gameStarts: starts,
    gameWins: wins,
    byGame,
    approximateSessionMs: sessionMs,
    sessions: store.sessions.length,
    enabled: analyticsEnabled(),
  };
}

export function exportAnalyticsCsv() {
  const store = loadStore();
  const lines = ["type,at,gameId,phaseIndex"];
  for (const ev of store.events) {
    lines.push(
      [ev.type, ev.at, ev.gameId ?? "", ev.phaseIndex ?? ""].map((c) => `"${String(c).replace(/"/g, '""')}"`).join(","),
    );
  }
  return lines.join("\n");
}
