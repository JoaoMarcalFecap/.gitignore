const API_BASE_URL = "http://127.0.0.1:8000";

const form = document.getElementById("birthdate-form");
const dateInput = document.getElementById("birthdate");
const messageBox = document.getElementById("message");
const resultSection = document.getElementById("result");
const titleEl = document.getElementById("apod-title");
const dateEl = document.getElementById("apod-date");
const mediaContainer = document.getElementById("media-container");
const explanationEl = document.getElementById("apod-explanation");

// Define o máximo como a data de hoje
const today = new Date().toISOString().split("T")[0];
dateInput.max = today;

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const value = dateInput.value;

  if (!value) {
    showMessage("Por favor, escolha uma data válida.", "error");
    return;
  }

  showMessage("Buscando imagem da NASA...", "info");
  resultSection.classList.add("hidden");

  try {
    const url = new URL("/api/apod", API_BASE_URL);
    url.searchParams.set("date_of_birth", value);

    const response = await fetch(url.toString());

    if (!response.ok) {
      const errorBody = await response.json().catch(() => null);
      const detail =
        errorBody?.detail ||
        "Não foi possível buscar a imagem. Tente novamente.";
      throw new Error(detail);
    }

    const data = await response.json();
    renderApod(data);
    hideMessage();
  } catch (error) {
    showMessage(error.message, "error");
  }
});

function renderApod(apod) {
  titleEl.textContent = apod.title || "Imagem do Dia da NASA";
  dateEl.textContent = `Data: ${apod.date}`;

  mediaContainer.innerHTML = "";

  if (apod.media_type === "image") {
    const img = document.createElement("img");
    img.src = apod.url;
    img.alt = apod.title || "Imagem NASA APOD";
    mediaContainer.appendChild(img);
  } else if (apod.media_type === "video") {
    const iframe = document.createElement("iframe");
    iframe.src = apod.url;
    iframe.allowFullscreen = true;
    mediaContainer.appendChild(iframe);
  } else {
    mediaContainer.textContent = "Tipo de mídia não suportado.";
  }

  explanationEl.textContent =
    apod.explanation ||
    "Nenhuma descrição disponível para esta imagem da NASA.";

  resultSection.classList.remove("hidden");
}

function showMessage(text, type) {
  messageBox.textContent = text;
  messageBox.classList.remove("hidden", "info", "error");
  messageBox.classList.add(type);
}

function hideMessage() {
  messageBox.classList.add("hidden");
}

