
# ⚙️ Microsserviço IA Review - Ateliê Digital

## 📖 Sobre o Projeto
O **Ateliê Digital** é um sistema web que funciona como um marketplace exclusivo para produtos artesanais. O objetivo da plataforma é conectar diretamente os artesãos independentes aos consumidores, oferecendo ferramentas para que os vendedores gerenciem seus negócios e os clientes encontrem produtos com facilidade e segurança.

Neste repositório encontra-se o microsserviço de **IA Review**. Dentro da arquitetura do sistema, ele é a API responsável por gerenciar consumir os comentários de produtos do *Catalog* e enviar para a IA gerar um resumo. 

Apesar de rodar de forma independente, este microsserviço se comunica ativamente com a API de *Catalog* (para resgatar dados dos comentários) e o *OpenRouter* para gerar o resumo com a IA disponível no momento.

## 🚀 Tecnologias e Recursos
Este microsserviço foi construído utilizando as seguintes tecnologias:

* **FastAPI:** Framework principal para a construção ágil da API.
* **Integrações Externas:** Comunicação com API do OpenRouter.
* **Ferramentas de Suporte:**
    * **uv:** Gerenciador de pacotes e ambientes virtuais ultrarrápido.

---

## ⚙️ Configuração do Ambiente

Para rodar este projeto, utilizaremos o **uv** para gerenciar o ambiente e as bibliotecas.

### 1. Instalação do uv
Se você ainda não tem o `uv` instalado, abra o seu terminal e execute o comando correspondente ao seu sistema operacional:

**No Linux (ou macOS):**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**No Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Criando o Ambiente Virtual
Na pasta raiz do projeto, crie um ambiente virtual limpo executando:
```bash
uv venv
```

Após a criação, **ative o ambiente virtual**:
* **Linux / macOS:**
    ```bash
    source .venv/bin/activate
    ```
* **Windows:**
    ```cmd
    .venv\Scripts\activate
    ```

### 3. Instalando as Bibliotecas
Com o ambiente ativado, instale as dependências listadas nas tecnologias utilizando o `uv`. Você pode instalar todas de uma vez através do seu arquivo de dependências (como o `pyproject.toml` ou `requirements.txt`):

```bash
uv pip install -r requirements.txt
```

*Caso precise instalar as bibliotecas manualmente para testar o ambiente, o comando base seria:*
```bash
uv pip install fastapi httpx openai
```

---

## ▶️ Como Executar a API

Você pode rodar o serviço em modo local de desenvolvimento diretamente via terminal.

### Opção 1: Execução Local

Para iniciar o servidor local de desenvolvimento, basta rodar:

```bash
fastapi dev
```
