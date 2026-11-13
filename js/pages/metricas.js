import { exportAnalyticsCsv, getAnalyticsSummary } from "../lib/analytics.js";

function render() {
  const root = document.querySelector("[data-metrics-root]");
  if (!root) return;
  const s = getAnalyticsSummary();
  const rows = Object.entries(s.byGame)
    .sort((a, b) => b[1].starts - a[1].starts)
    .map(
      ([id, g]) =>
        `<tr><td>${id}</td><td>${g.starts}</td><td>${g.phases}</td><td>${g.wins}</td></tr>`,
    )
    .join("");
  const mins = Math.round(s.approximateSessionMs / 60000);
  root.innerHTML = `
    <div class="metrics-grid">
      <div class="metric-tile"><strong>${s.gameStarts}</strong> aberturas de jogo</div>
      <div class="metric-tile"><strong>${s.gameWins}</strong> campanhas completas</div>
      <div class="metric-tile"><strong>${s.sessions}</strong> visitas gravadas</div>
      <div class="metric-tile"><strong>${mins}</strong> min (sessão aprox.)</div>
    </div>
  <p class="doc-lead">Métricas ficam só neste aparelho. Desative em <a href="../index.html">Início</a> → Acessibilidade.</p>
    <table class="doc-table">
      <thead><tr><th>Jogo</th><th>Aberturas</th><th>Fases</th><th>Vitórias</th></tr></thead>
      <tbody>${rows || "<tr><td colspan=\"4\">Sem dados ainda — brinque um jogo!</td></tr>"}</tbody>
    </table>
    <button type="button" class="btn-export" data-export>Exportar CSV</button>
  `;
  root.querySelector("[data-export]")?.addEventListener("click", () => {
    const blob = new Blob([exportAnalyticsCsv()], { type: "text/csv;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "gamemix-metricas.csv";
    a.click();
    URL.revokeObjectURL(a.href);
  });
}

render();
