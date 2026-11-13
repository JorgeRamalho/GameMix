const PREFS_KEY = "gamemix-prefs-v1";

const defaults = {
  textScale: 1,
  reduceMotion: false,
  analytics: true,
};

export function loadPrefs() {
  try {
    return { ...defaults, ...JSON.parse(localStorage.getItem(PREFS_KEY) || "{}") };
  } catch {
    return { ...defaults };
  }
}

export function savePrefs(partial) {
  const next = { ...loadPrefs(), ...partial };
  try {
    localStorage.setItem(PREFS_KEY, JSON.stringify(next));
  } catch {
    /* segue com memória */
  }
  applyPrefs(next);
  return next;
}

export function applyPrefs(prefs = loadPrefs()) {
  const root = document.documentElement;
  const scale = Math.min(1.35, Math.max(1, Number(prefs.textScale) || 1));
  root.style.setProperty("--text-scale", String(scale));
  if (prefs.reduceMotion) root.dataset.reduceMotion = "1";
  else delete root.dataset.reduceMotion;
}

export function mountPreferencesPanel(container) {
  if (!container) return;
  const prefs = loadPrefs();
  container.innerHTML = `
    <details class="prefs-panel">
      <summary>Acessibilidade e privacidade</summary>
      <div class="prefs-body">
        <label class="prefs-row">
          <span>Texto maior</span>
          <input type="range" min="1" max="1.35" step="0.05" value="${prefs.textScale}" data-pref-text>
        </label>
        <label class="prefs-row prefs-check">
          <input type="checkbox" data-pref-motion ${prefs.reduceMotion ? "checked" : ""}>
          <span>Reduzir animações</span>
        </label>
        <label class="prefs-row prefs-check">
          <input type="checkbox" data-pref-analytics ${prefs.analytics !== false ? "checked" : ""}>
          <span>Métricas locais (só neste aparelho)</span>
        </label>
      </div>
    </details>
  `;
  const text = container.querySelector("[data-pref-text]");
  const motion = container.querySelector("[data-pref-motion]");
  const analytics = container.querySelector("[data-pref-analytics]");
  text?.addEventListener("input", () => savePrefs({ textScale: Number(text.value) }));
  motion?.addEventListener("change", () => savePrefs({ reduceMotion: motion.checked }));
  analytics?.addEventListener("change", () => savePrefs({ analytics: analytics.checked }));
}
