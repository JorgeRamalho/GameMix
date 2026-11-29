# GameMix

Ateliê de microjogos educativos para crianças de 3 a 8 anos, em português, com 10 fases, estrelas e sem anúncios.

🌐 **Site:** [https://gamemix.vercel.app/](https://gamemix.vercel.app/)  
📂 **Repositório:** [github.com/JorgeRamalho/GameMix](https://github.com/JorgeRamalho/GameMix)

## Sobre

O GameMix transforma uma brincadeira curta em aprendizado mensurável: memória, contagem, coordenação e vocabulário, com narração em português e progresso guardado no próprio aparelho. Não há cadastro nem anúncios. Famílias e a educação infantil usam a versão no navegador; escolas e laboratórios podem usar a versão em Python no computador.

**Em uma frase:** brincar curto e aprender de verdade — memória, contagem e coordenação em português.

| Canal | Pasta | Uso |
| --- | --- | --- |
| Navegador, instalável | raiz (`index.html`) | Produção: 20 jogos e voz |
| Python com Pygame | [`python/`](./python/) | Laboratório e escolas, no computador, sem internet depois de instalar |

O mapa do produto está em [`docs/roadmap.md`](./docs/roadmap.md).

## Funcionalidades

- Vinte jogos no navegador: Memória, Matemática, Inglês (a palavra é ouvida e o significado aparece em português), Adivinhar animal, Ligar, Ordenar, Sequência, Semáforo, Sombras, Colorir, Quebra-cabeça, Pescaria, Caça ao tesouro, Tiro ao alvo, Blocos, Pênalti, Corrida, Guerra espacial, Snake e Tetris.
- Campanha de 10 fases com estrelas. O progresso fica no navegador (`gamemix-progress-v1`); nada é enviado a um servidor do projeto.
- Narração em português na entrada de cada jogo e no começo da fase, pela voz do próprio navegador.
- Instalação como aplicativo pelo navegador (manifesto em `config/manifest.webmanifest`).
- Ajustes no aparelho: texto maior, menos animação e métricas locais opcionais.
- Páginas para educadores (habilidades e referência à BNCC), privacidade (dados locais e LGPD), sobre, métricas e página para baixar o executável.
- Versão em Python para o computador, com os jogos Snake, Memória, Matemática, Tiro ao alvo, Semáforo, Ordenar, Sequência e Tetris. Os demais cartões ainda mostram um aviso de que a versão do navegador é a completa. As estrelas ficam em `~/.gamemix/progress.json`.

## Tecnologias

- HTML, CSS e JavaScript em módulos, sem biblioteca de interface
- Manifesto para instalar o site no navegador (PWA)
- Node.js só para o servidor local (`scripts/static.mjs`) e para os testes
- Playwright, nos perfis de celular, tela estreita, tela média e computador
- Python 3 e Pygame CE
- GitHub Actions para os testes e para a publicação do site

## Como executar

O site é estático, mas o `index.html` carrega `js/app.js` como módulo. Por isso o caminho previsto é um servidor local, não abrir o arquivo direto no navegador.

```bash
git clone https://github.com/JorgeRamalho/GameMix.git
cd GameMix
npm install
npm run dev
```

O aplicativo abre em `http://127.0.0.1:4173` (porta `4173`, ou a variável `PORT`). No menu do navegador dá para instalar o site como aplicativo. Publicação, link público e arquivo para baixar: [`docs/CLOUD.md`](./docs/CLOUD.md) e [`pages/baixar.html`](./pages/baixar.html).

Para ver o endereço na rede local, com o servidor já rodando:

```bash
npm run share
```

### Versão para computador (Python)

Requer Python 3.10 ou superior.

```bash
cd python
python -m venv .venv
```

No Windows:

```powershell
.\.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

No Linux ou no macOS:

```bash
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

O executável para Windows sai de `python/scripts/build_exe.ps1` e gera `python/dist/GameMix.exe`.

### Testes

```bash
npm test
npm run ci
```

Os dois comandos rodam o Playwright. `npm run ci` é o mesmo comando usado no GitHub. O relatório abre com `npm run test:report`.

## Estrutura do projeto

O mapa completo está em [`docs/ESTRUTURA.md`](./docs/ESTRUTURA.md). A pasta [`docs/`](./docs/README.md) reúne o restante da documentação.

| Pasta ou arquivo | Função |
| --- | --- |
| `index.html` | Entrada do site e dos 20 jogos |
| `css/` | Estilos do tema, dos jogos e das páginas |
| `js/` | Aplicativo, jogos e bibliotecas |
| `pages/` | Educadores, privacidade, sobre, métricas e página para baixar |
| `config/` | Manifesto instalável e `robots.txt` |
| `assets/` | Ícone e fotos de animais |
| `python/` | Versão para computador, com Pygame |
| `scripts/` | Servidor local e compartilhamento na rede |
| `tests/` | Testes de ponta a ponta com Playwright |
| `docs/` | Documentação extra |

Outros textos:

- [Identidade visual](./docs/design-system.md)
- [Para educadores](./pages/educadores.html)
- [Privacidade](./pages/privacidade.html)
- [Modelo de uso escolar](./docs/modelo-negocio.md)
- [Métricas locais](./pages/metricas.html)
- [Sobre](./pages/sobre.html)
- [Mapa do produto](./docs/roadmap.md)

## Autor

**Jorge R. Barbosa**  
💼 LinkedIn: [jorge-ramalho-barbosa-aabb0417b](https://www.linkedin.com/in/jorge-ramalho-barbosa-aabb0417b/)  
👾 GitHub: [JorgeRamalho](https://github.com/JorgeRamalho)  
☎️ Contato: (41) 99143-4153

## Licença

Este projeto está sob a licença MIT.

Fotos de animais: ver [`assets/animals/CREDITS.md`](./assets/animals/CREDITS.md).
