# MobileFlix - Catálogo Interativo de Filmes & Séries

Este projeto é uma aplicação web completa (Frontend + Backend) que emula uma plataforma de streaming, desenvolvida para o **Checkpoint 1** da disciplina de Framework Application.

## 🚀 Propósito do Projeto

O **MobileFlix** permite que usuários gerenciem um catálogo de mídia de forma dinâmica. Os usuários podem navegar por filmes e séries, buscar por gêneros específicos, e realizar o cadastro de novos títulos com upload de capas e arquivos de vídeo simulados.

## 🛠️ Tecnologias Utilizadas

- **Backend:** Python com **FastAPI**.
- **Servidor:** Uvicorn (com Live Reload para desenvolvimento).
- **Frontend:** HTML5, CSS3 (Vanilla) e JavaScript (ES6+).
- **Templating:** Jinja2 (para renderização dinâmica do servidor).
- **Dados:** Base de dados simulada em memória (JSON-like) com validação via **Pydantic**.

## 📱 Funcionalidades & Como Acessar

### 1. Navegação Principal
- **Home (`/`):** Exibe o Hero banner (destaques), carrosséis de "Em Alta", "Continuar Assistindo" e o Catálogo completo (filtrado para não repetir destaques).
- **Filmes & Séries:** Links diretos no header que filtram o banco de dados por tipo.
- **Categorias:** Uma página dedicada que gera cards automáticos baseados nos gêneros cadastrados no sistema.

### 2. Busca Dinâmica
- No topo de qualquer página, digite no campo de pesquisa. O sistema filtra títulos, descrições e categorias em tempo real sem recarregar a página.

### 3. Cadastro Interativo (CRUD)
- Clique no botão **`+`** no cabeçalho para abrir o Modal de Cadastro.
- Escolha entre Filme ou Série. Ao escolher Série, o sistema habilita campos específicos para episódios.
- Os uploads de imagem e vídeo são processados localmente via Base64.
- Novos itens ganham um selo de **"Novo"** automaticamente no catálogo.

### 4. Gestão de Perfil & Dashboard
- O ícone de perfil no topo abre um menu rápido que mostra as séries que você já subiu, permitindo adicionar novos episódios rapidamente.

### 5. Responsividade Total
- O sistema foi otimizado para celulares e tablets (Mobile-First approach), com cabeçalho adaptativo e grids que se ajustam ao tamanho da tela.

## ⚙️ Como Executar Localmente

1. Certifique-se de ter o Python instalado.
2. Instale as dependências necessárias:
   ```bash
   pip install fastapi uvicorn pydantic jinja2
   ```
3. Execute o servidor a partir da raiz do projeto:
   ```bash
   uvicorn main:app --reload
   ```
4. Acesse no seu navegador: `http://localhost:8000`

---
*Projeto desenvolvido para fins acadêmicos - MobileFlix 2026*
