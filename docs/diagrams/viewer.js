import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";

const diagrams = [
  {
    id: "fluxo-registro-lancamento",
    title: "Fluxo de registro de lancamento",
    description:
      "Registro transacional, auditoria e publicacao do evento LancamentoRegistrado.",
    mmd: "./fluxo-registro-lancamento.mmd",
    svg: "./rendered/fluxo-registro-lancamento.svg",
  },
  {
    id: "fluxo-sincronizacao-consolidado",
    title: "Fluxo de sincronizacao com consolidado",
    description:
      "Publicacao no broker, consumo, idempotencia, persistencia e invalidacao de cache.",
    mmd: "./fluxo-sincronizacao-consolidado.mmd",
    svg: "./rendered/fluxo-sincronizacao-consolidado.svg",
  },
  {
    id: "fluxo-consulta-dashboard",
    title: "Fluxo de consulta do dashboard",
    description:
      "Consulta do frontend via proxy Next ate o svc-consolidado e seu cache/repositorio.",
    mmd: "./fluxo-consulta-dashboard.mmd",
    svg: "./rendered/fluxo-consulta-dashboard.svg",
  },
  {
    id: "mapa-componentes-e-arquivos",
    title: "Mapa de componentes e arquivos",
    description:
      "Relacao estrutural entre UI, servicos, broker, bancos e arquivos principais.",
    mmd: "./mapa-componentes-e-arquivos.mmd",
    svg: "./rendered/mapa-componentes-e-arquivos.svg",
  },
];

mermaid.initialize({
  startOnLoad: false,
  securityLevel: "loose",
  theme: "default",
});

function createCard(diagram) {
  const section = document.createElement("section");
  section.className = "diagram-card";
  section.innerHTML = `
    <h2>${diagram.title}</h2>
    <p class="diagram-meta">${diagram.description}</p>
    <div class="diagram-links">
      <a href="${diagram.mmd}" target="_blank" rel="noreferrer">Abrir fonte .mmd</a>
      <a href="${diagram.svg}" target="_blank" rel="noreferrer">Abrir SVG renderizado</a>
    </div>
    <div class="diagram-host">
      <div class="loading">Renderizando diagrama...</div>
    </div>
  `;
  return section;
}

async function renderDiagram(diagram, host) {
  const response = await fetch(diagram.mmd, { cache: "no-store" });
  if (!response.ok) {
    throw new Error(`Falha ao carregar ${diagram.mmd}: HTTP ${response.status}`);
  }

  const definition = await response.text();
  const { svg } = await mermaid.render(`mermaid-${diagram.id}`, definition);
  host.innerHTML = svg;
}

async function main() {
  const grid = document.getElementById("diagram-grid");

  for (const diagram of diagrams) {
    const card = createCard(diagram);
    grid.appendChild(card);
    const host = card.querySelector(".diagram-host");

    try {
      await renderDiagram(diagram, host);
    } catch (error) {
      const message =
        error instanceof Error ? error.message : "Falha desconhecida ao renderizar o diagrama.";
      host.innerHTML = `<div class="error">Nao foi possivel renderizar ${diagram.title}.\n\n${message}</div>`;
    }
  }
}

void main();
