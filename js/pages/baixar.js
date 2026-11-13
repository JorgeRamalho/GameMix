/**
 * Ajusta links de download conforme meta do site (publicação na nuvem).
 */
const meta = document.querySelector('meta[name="gamemix:public-url"]');
const release = document.querySelector('meta[name="gamemix:github-release"]');

const playLink = document.getElementById("cloud-play-link");
if (meta?.content && playLink) {
  playLink.href = meta.content;
  playLink.textContent = meta.content.replace(/^https?:\/\//, "");
}

const exeGithub = document.getElementById("exe-github");
const hint = document.getElementById("exe-release-hint");
if (release?.content && exeGithub && hint) {
  exeGithub.href = release.content;
  hint.hidden = false;
}

const local = document.getElementById("exe-local");
fetch("../downloads/GameMix.exe", { method: "HEAD" })
  .then((r) => {
    if (!r.ok && local) {
      local.classList.add("is-unavailable");
      local.textContent = "Build não no servidor — ver guia CLOUD";
      local.removeAttribute("download");
    }
  })
  .catch(() => {
    if (local) {
      local.textContent = "Siga docs/CLOUD.md para publicar o .exe";
    }
  });
