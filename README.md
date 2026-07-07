# organize_gdrive_files (FastAPI + Tesseract)

API mínima em FastAPI para extrair texto de imagens e PDF usando Tesseract.

## Estrutura do projeto

- `Dockerfile` — imagem Docker que instala Python, Tesseract OCR e `poppler-utils`
- `requirements.txt` — dependências Python
- `main.py` — app FastAPI principal
- `app/routers/api.py` — rota de upload/processamento
- `app/services/ocr_service.py` — lógica de OCR, classificação e extração de datas
- `app/utils/gdrive.py` — utilitários do Google Drive (se utilizados)

## Requisitos locais

- Python 3.11+
- Tesseract OCR instalado localmente (Windows: https://github.com/tesseract-ocr/tesseract)
- `poppler` instalado se você usar PDFs localmente, para `pdf2image`

## Instalação local

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Variável opcional

Se o executável do Tesseract não estiver no PATH:

```bash
# Windows PowerShell
$env:TESSERACT_CMD = 'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

## Rodando em desenvolvimento

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

A API estará disponível em `http://localhost:8000`.

## Endpoints

- `GET /` — status do serviço
- `POST /ocr/process` — processa upload de imagem ou PDF

### Exemplo de upload

Usando `curl`:

```bash
curl -X POST "http://localhost:8000/ocr/process" \
  -F "file=@/caminho/para/arquivo.pdf"
```

Resposta JSON:

```json
{
  "filename": "arquivo.pdf",
  "format": ".pdf",
  "doctype": "Nota_Fiscal",
  "docdate": "2024_02",
  "year": 2024,
  "month": 2,
  "text": "...texto extraído..."
}
```

## Docker

Use o diretório do projeto como contexto de build:

```bash
docker build -t organize_gdrive_n8n .
```

Execute o container:

```bash
docker run -p 8000:8000 organize_gdrive_n8n
```

No Docker, o serviço estará disponível em `http://localhost:8000`.

## Arquivos a enviar para Docker

Envie todo o diretório do projeto:

- `Dockerfile`
- `requirements.txt`
- `main.py`
- `app/`
- `README.md`
- `scripts/` (se desejar)

O `Dockerfile` já copia todo o conteúdo de `.` para `/app`, então todo o repositório deve estar no contexto de build.

## Observações

- O endpoint atual é `POST /ocr/process`, não `/ocr/upload`.
- Se quiser API mais forte, adicione modelos Pydantic para resposta e entrada.
