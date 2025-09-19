# WolffBot 🤖

WolffBot é um assistente de chatbot em Python que utiliza a API da Groq e a biblioteca LangChain. Ele pode responder a perguntas gerais ou basear suas respostas em informações extraídas de sites, arquivos PDF ou transcrições de vídeos do YouTube.

## Funcionalidades

- **Chat Padrão**: Converse diretamente com o modelo de linguagem Llama 3.1.
- **Contexto Aumentado**: Forneça uma URL, um arquivo PDF local ou um vídeo do YouTube para que o bot use esse conteúdo como base para as respostas.

## Instalação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/danilomarquess/wolffbot-langchain.git](https://github.com/danilomarquess/wolffbot-langchain.git)
    cd wolffbot-langchain
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    python -m venv venv
    # No Windows:
    # venv\Scripts\activate
    # No macOS/Linux:
    # source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure sua chave de API:**
    Crie um arquivo chamado `.env` na raiz do projeto e adicione sua chave da API da Groq:
    ```
    GROQ_API_KEY="SUA_CHAVE_API_SECRETA_AQUI"
    ```

## Como Usar

Execute o script principal a partir do seu terminal:

```bash
python main.py
```

Siga as instruções no console para selecionar uma fonte de dados ou iniciar um chat. Para encerrar a conversa, digite `x` e pressione Enter.