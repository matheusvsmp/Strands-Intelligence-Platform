# Projeto: Agentes de IA com Strand Agents e Amazon Bedrock

Este projeto tem como objetivo a criação de agentes de Inteligência Artificial utilizando a biblioteca Strand Agents e a plataforma Amazon Bedrock.

## Requisitos

- Python 3.11.9

## Instalação

1. Clone o repositório e acesse a pasta do projeto.
2. Crie um ambiente virtual:
   ```bash
   python -m venv .venv
   ```
3. Ative o ambiente virtual:
   - **Windows:**
     ```bash
     .venv\Scripts\activate
     ```
   - **Linux/Mac:**
     ```bash
     source .venv/bin/activate
     ```
4. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Configuração

1. Crie um arquivo `.env` na raiz do projeto.
2. Copie o conteúdo do arquivo `.env.example` (caso exista) para o seu `.env`.
3. Preencha os campos do `.env` com os parâmetros corretos para sua aplicação.

## Execução

Para iniciar o projeto, execute:
```bash
python main.py
```

## Observações

- Todas as configurações do agente devem ser feitas através do arquivo `.env`.
- Certifique-se de preencher corretamente todas as variáveis de ambiente necessárias para o funcionamento do projeto.