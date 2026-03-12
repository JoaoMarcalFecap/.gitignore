## Minha Imagem da NASA

Aplicação simples que mostra a imagem/vídeo astronômico do dia (APOD) da NASA para a data do seu nascimento.

- **Backend**: FastAPI em Python (pasta `backend`)
- **Frontend**: HTML/CSS/JS estático (pasta `frontend`)

---

## 1. Pré‑requisitos

- **Python 3.10+** instalado (no Windows já está como `python`)
- Acesso à internet para consumir a API da NASA
- Conta na NASA para gerar uma **API Key** gratuita: `https://api.nasa.gov/`

---

## 2. Configurar o backend

No PowerShell, dentro da pasta do projeto:

```powershell
cd C:\Users\25012070\Documents\sitenasa
```

### 2.1. Instalar dependências

```powershell
python -m pip install -r backend\requirements.txt
```

### 2.2. Criar o arquivo `.env` do backend

Crie o arquivo `backend/.env` (se ainda não existir) com o conteúdo:

```env
UInctVnezBiMvPRMSna10rX8Icgn2bOfuQuTsQ
```

Substitua `SUA_CHAVE_AQUI` pela API Key gerada em `https://api.nasa.gov/`.

> **Importante**: `backend/.env` já está no `.gitignore` para **não** ir para o GitHub.

### 2.3. Subir o servidor FastAPI

Ainda na raiz do projeto:

```powershell
cd backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Você deve ver algo como:

```text
Uvicorn running on http://127.0.0.1:8000
```

Deixe esse terminal aberto rodando.

Para testar rápido o backend:

- Acesse `http://127.0.0.1:8000/` → deve retornar JSON com `"status": "ok"`.

---

## 3. Abrir o frontend

Com o backend rodando, em outro terminal ou pelo Explorer:

1. Vá até a pasta:

   ```powershell
   cd C:\Users\25012070\Documents\sitenasa\frontend
   ```

2. Abra o arquivo `index.html` no navegador (duplo clique ou arrastar para uma aba do navegador).

   - O JavaScript (`main.js`) já está configurado para chamar o backend em `http://127.0.0.1:8000`.

> Se preferir, você pode usar uma extensão como **Live Server** do VS Code para servir o `index.html`, mas não é obrigatório.

---

## 4. Como testar o site

1. Confirme que o backend está rodando em `http://127.0.0.1:8000/`.
2. No navegador, com o `index.html` aberto:
   - Escolha uma **data de nascimento** no campo de data.
   - Clique em **“Ver imagem da NASA”**.
3. Se tudo estiver correto:
   - O site vai mostrar **título**, **data**, **imagem ou vídeo** e a **explicação** da NASA para aquele dia.

Se aparecer uma mensagem de erro dizendo que não foi possível conectar à API da NASA, verifique:

- Se o computador está com acesso à internet.
- Se a chave em `backend/.env` (`NASA_API_KEY`) está correta.
- Se não há firewall/proxy bloqueando acesso a `https://api.nasa.gov/`.

