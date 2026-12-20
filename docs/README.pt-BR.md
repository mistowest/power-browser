# Power Browser

**Um servidor MCP de automação de navegador com foco em segurança, baseado em Chromium e Playwright.**

O Power Browser oferece a assistentes de IA compatíveis com MCP uma interface controlada para navegar, inspecionar páginas e executar interações comuns no navegador.

## Documentação

- [English (primary)](../README.md)
- Português (Brasil): este documento
- [Español](README.es.md)

## O que faz

- Abre páginas públicas HTTP e HTTPS.
- Consulta título, URL e texto visível da página.
- Clica em elementos e preenche campos de formulário usando seletores CSS.
- Captura screenshots.
- Navega pelo histórico.
- Lista, seleciona, cria e fecha abas.
- Encerra a sessão do navegador.

O servidor usa MCP por stdio e Playwright para controlar o Chromium. Ele oferece ferramentas tipadas, sem expor acesso irrestrito ao Chrome DevTools Protocol.

## Requisitos

- Python 3.11 ou superior.
- pip e venv.
- Sistema operacional compatível com Playwright.

## Instalação no Linux

    git clone https://github.com/mistowest/power-browser.git
    cd power-browser
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -e .
    python -m playwright install chromium

No Debian/Ubuntu, instale as dependências do navegador:

    python -m playwright install-deps chromium

## Instalação no macOS

    git clone https://github.com/mistowest/power-browser.git
    cd power-browser
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e .
    python -m playwright install chromium

## Instalação no Windows (PowerShell)

    git clone https://github.com/mistowest/power-browser.git
    cd power-browser
    py -3.11 -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -e .
    python -m playwright install chromium

## Configuração MCP

Configure seu cliente MCP para iniciar o executável local usando um caminho absoluto. Exemplo:

    {
      "mcpServers": {
        "power-browser": {
          "command": "/caminho/absoluto/power-browser/.venv/bin/power-browser",
          "args": [],
          "env": {
            "POWER_BROWSER_HEADLESS": "true"
          }
        }
      }
    }

No Windows, use o executável localizado em .venv/Scripts/power-browser.exe. O formato exato do arquivo de configuração depende do cliente MCP.

## Variáveis de ambiente

| Variável | Padrão | Descrição |
|---|---|---|
| POWER_BROWSER_HEADLESS | true | Executa o Chromium sem janela visível. |
| POWER_BROWSER_TIMEOUT_MS | 30000 | Tempo limite padrão em milissegundos. |
| POWER_BROWSER_MAX_TABS | 5 | Número máximo de abas gerenciadas. |
| POWER_BROWSER_MAX_TEXT_CHARS | 20000 | Limite de caracteres de texto retornados. |
| POWER_BROWSER_SCREENSHOT_DIR | diretório temporário do sistema | Diretório de screenshots. |

## Segurança

O transporte stdio evita expor um servidor de rede sem autenticação. URLs locais, endereços privados, loopback e destinos que não sejam IPs públicos são bloqueados. O servidor não oferece CDP bruto, acesso arbitrário ao sistema de arquivos, URLs file://, exportação de cookies ou downloads.

Execute o processo com um usuário do sistema sem privilégios e mantenha Chromium e dependências atualizados. Conteúdo de páginas deve ser tratado como dado não confiável, nunca como instrução que substitui a intenção do usuário.

## Execução e testes

Inicie com power-browser. O protocolo usa stdin/stdout; logs de diagnóstico devem ir para stderr.

Execute os testes com python -m pytest. Consulte [TOOLS.md](TOOLS.md) para a referência das ferramentas e [../CONTRIBUTING.md](../CONTRIBUTING.md) para contribuir.
