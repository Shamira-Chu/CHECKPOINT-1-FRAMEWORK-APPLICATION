from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel


# --------------------------------------------------
# CRIANDO A APLICAÇÃO
# --------------------------------------------------

app = FastAPI()


# --------------------------------------------------
# CONFIGURAÇÃO DE ARQUIVOS ESTÁTICOS
# --------------------------------------------------

app.mount("/static", StaticFiles(directory="static"), name="static")


# --------------------------------------------------
# CONFIGURAÇÃO DE TEMPLATES HTML
# --------------------------------------------------

templates = Jinja2Templates(directory="templates")


# --------------------------------------------------
# BASE DE DADOS SIMULADA
# --------------------------------------------------

filmes = [
    {
        "id": 1,
        "titulo": "Demon Slayer",
        "descricao": "Um jovem perde sua família para demônios e se torna um caçador.",
        "categoria": "Anime",
        "tipo": "Série",
        "nome_episodio": "Episódio 1 - Crueldade",
        "classificacao": "+16",
        "ano": 2019,
        "imagem": "https://spacegeek.net.br/wp-content/uploads/2025/04/Especiais-de-Demon-Slayer-Kimetsu-no-Yaiba-ja-estao-na-Crunchyroll.jpg",
        "arquivo_midia": "video_mock_ds.mp4",
        "is_new": False
    },
    {
        "id": 2,
        "titulo": "Interstellar",
        "descricao": "Uma jornada espacial para salvar a humanidade.",
        "categoria": "Ficção",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+10",
        "ano": 2014,
        "imagem": "https://occ-0-8407-2219.1.nflxso.net/dnm/api/v6/6AYY37jfdO6hpXcMjf9Yu5cnmO0/AAAABXlGE_81TVyWadhxe1mRoHwHbu-k4-niKIcCPL3MDPgdSBfNsSxNF1HqtOZDu5czYMzMY_Z2a7S08C1RGwI_CX0z-MAR-a1dVdHz.jpg?r=835",
        "arquivo_midia": "video_mock_interstellar.mp4",
        "is_new": False
    },
    {
        "id": 3,
        "titulo": "The Batman",
        "descricao": "O vigilante de Gotham enfrenta um novo inimigo.",
        "categoria": "Ação",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+14",
        "ano": 2022,
        "imagem": "https://heroichollywood.com/wp-content/uploads/2020/07/Batman_Mask_of_the_Phantasm_Netflix.jpg",
        "arquivo_midia": "video_mock_batman.mp4",
        "is_new": False
    },
    {
        "id": 4,
        "titulo": "One Piece: A Série",
        "descricao": "Monkey D. Luffy e sua tripulação pirata exploram um mundo fantástico de oceanos...",
        "categoria": "Aventura",
        "tipo": "Série",
        "nome_episodio": "Episódio 1 - Romance Dawn",
        "classificacao": "+14",
        "ano": 2023,
        "imagem": "https://rollingstone.com.br/wp-content/uploads/2026/03/Segunda-temporada-de-ONE-PIECE-A-Serie-estreia-com-100-de-aprovacao-da-critica-800x450.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 5,
        "titulo": "Cruella",
        "descricao": "A jovem vigarista Estella faz amizade com uma dupla de jovens ladrões e constrói...",
        "categoria": "Comédia",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+12",
        "ano": 2021,
        "imagem": "https://image.tmdb.org/t/p/w500/rTh4K5uw9HypmpGslcKd4QfHl93.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 6,
        "titulo": "Bloodhounds",
        "descricao": "Dois jovens boxeadores se unem a um credor benevolente para destruir um agiota implacável.",
        "categoria": "Ação",
        "tipo": "Série",
        "nome_episodio": "Episódio 1",
        "classificacao": "+16",
        "ano": 2023,
        "imagem": "https://i.redd.it/bsor54a9gkpe1.jpeg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 7,
        "titulo": "Avatar",
        "descricao": "Um fuzileiro paraplégico despachado para a lua Pandora em uma missão única...",
        "categoria": "Ficção",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+12",
        "ano": 2009,
        "imagem": "https://www.salvadorshopping.com.br/storage/news/avatar_3_app__1280x880-36210555.webp",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 8,
        "titulo": "Joker",
        "descricao": "Arthur Fleck trabalha como palhaço para uma agência de talentos e, toda semana, precisa comparecer...",
        "categoria": "Suspense",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+16",
        "ano": 2019,
        "imagem": "https://m.media-amazon.com/images/M/MV5BMGQ1ZGZmNTAtM2MyYi00NmZhLTkwYmYtNTNlZDRhMzU2ZTgwXkEyXkFqcGdeQW1yb3NzZXI@._V1_.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 9,
        "titulo": "Spider Man 2",
        "descricao": "Peter Parker tenta equilibrar sua vida como um estudante universitário e um super-herói...",
        "categoria": "Ação",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+10",
        "ano": 2004,
        "imagem": "https://occ-0-8407-2218.1.nflxso.net/dnm/api/v6/6AYY37jfdO6hpXcMjf9Yu5cnmO0/AAAABQC2LU2UWBVqcoPWhJg4WzjFyglB8tfFmA78OuLSouo7XQcGB92sp60A6wn3vz0rQP6TT6_Wmc6U3dTjBoGHGzKGZksx2XUKblRU.jpg?r=3b7",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 10,
        "titulo": "Titanic",
        "descricao": "Um artista pobre e uma jovem rica se conhecem e se apaixonam na fatídica viagem inaugural do Titanic.",
        "categoria": "Romance",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+12",
        "ano": 1997,
        "imagem": "https://upload.wikimedia.org/wikipedia/pt/2/22/Titanic_poster.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 11,
        "titulo": "Wonder Woman 1984",
        "descricao": "Mulher Maravilha enfrenta dois novos inimigos durante a Guerra Fria.",
        "categoria": "Ação",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+12",
        "ano": 2020,
        "imagem": "https://image.tmdb.org/t/p/w500/8UlWHLMpgZm9bx6QYh0NFoq67TZ.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 12,
        "titulo": "Red: Crescer é uma Fera",
        "descricao": "Mei Lee se transforma em um panda vermelho gigante quando fica muito animada.",
        "categoria": "Animação",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "Livre",
        "ano": 2022,
        "imagem": "https://image.tmdb.org/t/p/w500/fOy2Jurz9k6RnJnMUMRDAgBwru2.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 13,
        "titulo": "Ad Astra",
        "descricao": "Um astronauta viaja aos confins do sistema solar para encontrar seu pai.",
        "categoria": "Ficção",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+14",
        "ano": 2019,
        "imagem": "https://image.tmdb.org/t/p/w500/xBHvZcjRiWyobQ9kxBhO6B2dtRI.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 14,
        "titulo": "Oppenheimer",
        "descricao": "A história do cientista americano J. Robert Oppenheimer e seu papel no desenvolvimento da bomba atômica.",
        "categoria": "Drama",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+16",
        "ano": 2023,
        "imagem": "https://image.tmdb.org/t/p/w500/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 15,
        "titulo": "Barbie",
        "descricao": "Barbie e Ken deixam o mundo aparentemente perfeito de Barbieland.",
        "categoria": "Comédia",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+12",
        "ano": 2023,
        "imagem": "https://image.tmdb.org/t/p/w500/iuFNMS8U5cb6xfzi51Dbkovj7vM.jpg",
        "arquivo_midia": None,
        "is_new": False
    },
    {
        "id": 16,
        "titulo": "Duna: Parte 2",
        "descricao": "Paul Atreides se une a Chani e aos Fremen enquanto busca vingança.",
        "categoria": "Ficção",
        "tipo": "Filme",
        "nome_episodio": None,
        "classificacao": "+14",
        "ano": 2024,
        "imagem": "https://irs.www.warnerbros.com.br/hero-banner-v2-tablet-jpeg/movies/media/browser/DUNE_PART2_INTL_ALT_H_DD_KA_TT_3840x2160_300dpi_BR.jpg",
        "arquivo_midia": None,
        "is_new": False
    }
]


# --------------------------------------------------
# MODELO DE DADOS (PYDANTIC)
# --------------------------------------------------

class Filme(BaseModel):
    titulo: str
    descricao: str
    categoria: str
    tipo: str
    classificacao: str
    ano: int
    nome_episodio: str | None = None
    imagem: str | None = None
    arquivo_midia: str | None = None


# --------------------------------------------------
# ROTA PRINCIPAL (SITE)
# --------------------------------------------------

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    # IDs das listas especiais
    em_alta_ids = [4, 7, 8, 9]
    continuar_ids = [5, 6, 1]
    sugestoes_ids = [11, 12, 13, 14, 15, 16]
    
    # Catálogo apenas com os filmes que não estão nas listas acima
    filmes_catalogo = [f for f in filmes if f["id"] not in em_alta_ids and f["id"] not in continuar_ids and f["id"] not in sugestoes_ids]

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "filmes": filmes,
            "filmes_catalogo": filmes_catalogo,
            "sugestoes_ids": sugestoes_ids
        }
    )

# --------------------------------------------------
# TELA DE DETALHES / STREAMING
# --------------------------------------------------

@app.get("/assistir/{filme_id}", response_class=HTMLResponse)
def pagina_assistir(request: Request, filme_id: int):
    filme_encontrado = None
    for f in filmes:
        if f["id"] == filme_id:
            filme_encontrado = f
            break
            
    if not filme_encontrado:
        return HTMLResponse(content="<h1>Filme não encontrado</h1>", status_code=404)
        
    return templates.TemplateResponse(
        "detalhes.html",
        {
            "request": request,
            "filme": filme_encontrado
        }
    )

# --------------------------------------------------
# TELAS DE NAVEGAÇÃO
# --------------------------------------------------

@app.get("/filmes_lista", response_class=HTMLResponse)
def listar_apenas_filmes(request: Request):
    filmes_filtrados = [f for f in filmes if f["tipo"] == "Filme"]
    return templates.TemplateResponse("lista.html", {"request": request, "titulo": "Filmes", "filmes": filmes_filtrados})

@app.get("/series_lista", response_class=HTMLResponse)
def listar_apenas_series(request: Request):
    filmes_filtrados = [f for f in filmes if f["tipo"] == "Série"]
    return templates.TemplateResponse("lista.html", {"request": request, "titulo": "Séries", "filmes": filmes_filtrados})

@app.get("/categorias", response_class=HTMLResponse)
def listar_categorias_cards(request: Request):
    # Obter categorias únicas
    categorias = list(set([f["categoria"] for f in filmes]))
    return templates.TemplateResponse("categorias.html", {"request": request, "categorias": categorias})

@app.get("/categoria/{nome_categoria}", response_class=HTMLResponse)
def listar_por_categoria_nome(request: Request, nome_categoria: str):
    filmes_filtrados = [f for f in filmes if f["categoria"].lower() == nome_categoria.lower()]
    titulo_formatado = f"Categoria: {nome_categoria.title()}"
    return templates.TemplateResponse("lista.html", {"request": request, "titulo": titulo_formatado, "filmes": filmes_filtrados})

# --------------------------------------------------
# LISTAR TODOS OS FILMES (API REST)
# --------------------------------------------------

@app.get("/filmes")
def listar_filmes():
    return filmes

@app.get("/filmes_catalogo_json")
def listar_catalogo_sem_duplicatas_json():
    em_alta_ids = [4, 7, 8, 9]
    continuar_ids = [5, 6, 1]
    sugestoes_ids = [11, 12, 13, 14, 15, 16]
    filmes_catalogo = [f for f in filmes if f["id"] not in em_alta_ids and f["id"] not in continuar_ids and f["id"] not in sugestoes_ids]
    return filmes_catalogo


# --------------------------------------------------
# BUSCAR FILME POR ID (PATH PARAMETER)
# --------------------------------------------------

@app.get("/filmes/{filme_id}")
def buscar_filme(filme_id: int):

    for filme in filmes:
        if filme["id"] == filme_id:
            return filme

    return {"erro": "Filme não encontrado"}


# --------------------------------------------------
# FILTRAR FILMES POR CATEGORIA (QUERY PARAMETER)
# --------------------------------------------------

@app.get("/buscar")
def buscar_categoria(query: str):

    resultado = []

    for filme in filmes:
         if query.lower() in filme["titulo"].lower() \
            or query.lower() in filme["categoria"].lower() \
            or query.lower() in filme["descricao"].lower():
            resultado.append(filme)

    return resultado


# --------------------------------------------------
# CADASTRAR NOVO FILME
# --------------------------------------------------

@app.post("/filmes")
def cadastrar_filme(filme: Filme):

    novo_filme = filme.dict()

    novo_filme["id"] = len(filmes) + 1
    novo_filme["is_new"] = True
    
    # Se a pessoa não subiu imagem, coloca o placeholder
    if not novo_filme.get("imagem"):
        novo_filme["imagem"] = "https://image.tmdb.org/t/p/w500/rTh4K5uw9HypmpGslcKd4QfHl93.jpg"

    filmes.append(novo_filme)

    return {
        "mensagem": "Filme cadastrado com sucesso",
        "filme": novo_filme
    }