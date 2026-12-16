const stages = {
  message: document.querySelector("#message-stage"),
  landing: document.querySelector("#landing-stage"),
  debrief: document.querySelector("#debrief-stage"),
};
const statusMessage = document.querySelector("#status");

function showStage(name) {
  for (const [stageName, element] of Object.entries(stages)) {
    element.hidden = stageName !== name;
  }
  statusMessage.textContent = "";
  window.scrollTo({ top: 0, behavior: "smooth" });
}

async function recordEvent(eventType) {
  const response = await fetch("/api/event", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ event_type: eventType }),
  });
  if (!response.ok) {
    const result = await response.json();
    throw new Error(result.error || "No se pudo guardar el evento local.");
  }
}

async function updateSummary() {
  const response = await fetch("/api/summary");
  if (!response.ok) {
    throw new Error("No se pudo consultar el resumen local.");
  }
  const result = await response.json();
  document.querySelector("#summary").textContent =
    `${result.total} eventos genéricos guardados en esta base local.`;
}

async function advance(eventType, nextStage) {
  statusMessage.textContent = "Registrando únicamente el evento de práctica...";
  try {
    await recordEvent(eventType);
    showStage(nextStage);
    if (nextStage === "debrief") {
      await updateSummary();
    }
  } catch (error) {
    statusMessage.textContent = `${error.message} No se avanzó de etapa.`;
  }
}

document.querySelector("#open-demo").addEventListener("click", () => {
  advance("message_opened", "landing");
});
document.querySelector("#continue-learning").addEventListener("click", () => {
  advance("demo_page_viewed", "debrief");
});
document.querySelector("#restart").addEventListener("click", () => {
  showStage("message");
});
