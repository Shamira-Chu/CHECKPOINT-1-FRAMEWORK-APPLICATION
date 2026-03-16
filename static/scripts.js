const slides = document.querySelectorAll(".hero-slide")

let current = 0

function changeSlide(){

slides[current].classList.remove("active")

current++

if(current >= slides.length){
current = 0
}

slides[current].classList.add("active")

}

setInterval(changeSlide, 5000)

function showToast(message, callback) {
    const toast = document.getElementById("toast");
    toast.innerText = message;
    toast.classList.add("show");
    setTimeout(() => {
        toast.classList.remove("show");
        if(callback) callback();
    }, 2500);
}

function getBase64(file) {
    return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.readAsDataURL(file);
        reader.onload = () => resolve(reader.result);
        reader.onerror = error => reject(error);
    });
}



// --------------------------------------------------
// ABRIR MODAL
// --------------------------------------------------
// Elementos do Dropdown
const profileBtn = document.getElementById("profileBtn")
const profileDropdown = document.getElementById("profileDropdown")

// Modal elements
const modal = document.getElementById("movieModal")
const closeBtn = document.querySelector(".close-modal")

// Abrir Dropdown
if (profileBtn) {
    profileBtn.addEventListener("click", (e) => {
        e.stopPropagation(); // Impede que o clique feche imediatamente
        profileDropdown.classList.toggle("show")
    })
}

// Fechar Dropdown ao clicar fora
window.addEventListener("click", (e) => {
    if (!e.target.matches('.profile-icon')) {
        if (profileDropdown && profileDropdown.classList.contains('show')) {
            profileDropdown.classList.remove('show')
        }
    }
})

// Abrir Modal pelo Botão Principal (+)
const btnAddMovies = document.querySelectorAll(".add-movie")
btnAddMovies.forEach(btn => {
    btn.addEventListener("click", () => {
        // Limpar os campos ao abrir para um NOVO registro
        document.getElementById("titulo").value = ""
        document.getElementById("tipo").value = "Filme"
        toggleEpisodioCampos()
        modal.style.display = "flex"
    })
})

// Abrir Modal pelo Dropdown de "Continuar Upload" (Mini Dashboard)
const seriesUploadBtns = document.querySelectorAll(".series-upload-btn")
seriesUploadBtns.forEach(btn => {
    btn.addEventListener("click", () => {
        const serieNome = btn.getAttribute("data-serie")
        
        // Pré-preenche os campos para Continuar a Série
        document.getElementById("titulo").value = serieNome
        document.getElementById("tipo").value = "Série"
        toggleEpisodioCampos() // Força a exibir campo de nome de epsódio e video

        modal.style.display = "flex"
        profileDropdown.classList.remove("show") // Fecha o menu
    })
})

// Fechar modal pelo (X)
if (closeBtn) {
    closeBtn.addEventListener("click", () => {
        modal.style.display = "none"
    })
}

document.getElementById("imagem").addEventListener("change", function() {
    const fileName = this.files.length > 0 ? this.files[0].name : "Nenhuma imagem selecionada";
    document.getElementById("file-name").innerText = fileName;
})

document.getElementById("arquivo_midia").addEventListener("change", function() {
    const fileName = this.files.length > 0 ? this.files[0].name : "Nenhum vídeo selecionado";
    document.getElementById("video-file-name").innerText = fileName;
})

function toggleEpisodioCampos() {
    const tipo = document.getElementById("tipo").value;
    const episodioContainer = document.getElementById("episodio-container");
    
    if (tipo === "Série") {
        episodioContainer.style.display = "flex";
    } else {
        episodioContainer.style.display = "flex"; // Always show it for both actually based on new rules, just renamed to Video file
    }
}


// --------------------------------------------------
// SALVAR FILME
// --------------------------------------------------

async function salvarFilme() {

    const titulo = document.getElementById("titulo").value
    const categoria = document.getElementById("categoria").value
    const tipo = document.getElementById("tipo").value
    const ano = document.getElementById("ano").value
    const descricao = document.getElementById("descricao").value
    const classificacao = document.getElementById("classificacao").value
    const nome_episodio = document.getElementById("nome_episodio").value 

    // Validation for Series
    const videoInput = document.getElementById("arquivo_midia")
    if (tipo === "Série") {
        if (!nome_episodio || videoInput.files.length === 0) {
            alert("Para Séries, é obrigatório preencher o Nome do Episódio e anexar o Arquivo de Vídeo.");
            return;
        }
    }

    // Lógica simples para lidar com imagem, criando uma URL local do objeto arquivo
    const imageInput = document.getElementById("imagem")
    let imagem_url = ""
    if (imageInput.files.length > 0) {
        imagem_url = await getBase64(imageInput.files[0])
    }

    let video_url = ""
    if (videoInput.files.length > 0) {
        video_url = await getBase64(videoInput.files[0])
    }

    const response = await fetch("/filmes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            titulo,
            categoria,
            tipo,
            ano,
            descricao,
            classificacao,
            imagem: imagem_url,
            nome_episodio: nome_episodio,
            arquivo_midia: video_url
        })
    })

    const data = await response.json()

    // Fechar Modal
    document.getElementById("movieModal").style.display = "none"

    // Mostrar Toast e recarregar
    showToast(data.mensagem, () => {
        location.reload()
    });
}

const searchInput = document.getElementById("searchInput")

searchInput.addEventListener("keyup", async () => {

    const query = searchInput.value.trim()

    // Controle de UX: Esconder as outras sessões para focar na pesquisa (Estilo Netflix real)
    const heroSection = document.getElementById("hero-section")
    const emAltaSection = document.getElementById("em-alta-section")
    const continuarAssistindoSection = document.getElementById("continuar-assistindo-section")
    const sugestoesSection = document.getElementById("sugestoes-section")
    const catalogoTitle = document.getElementById("catalogo-title")

    if (query.length > 0) {
        heroSection.style.display = "none"
        emAltaSection.style.display = "none"
        continuarAssistindoSection.style.display = "none"
        sugestoesSection.style.display = "none"
        catalogoTitle.innerText = `Resultados da busca por: "${query}"`
        var urlFetch = `/buscar?query=${query}`
    } else {
        heroSection.style.display = "block"
        emAltaSection.style.display = "block"
        continuarAssistindoSection.style.display = "block"
        sugestoesSection.style.display = "block"
        catalogoTitle.innerText = "Catálogo"
        var urlFetch = `/filmes_catalogo_json` // Rota para buscar os filmes sem duplicatas
    }

    const response = await fetch(urlFetch)

    const filmes = await response.json()

    // Select the catalog div to render the searched movies
    const catalogContainer = document.querySelector(".catalog")

    // Clear previous results
    catalogContainer.innerHTML = ""

    if (filmes.length === 0) {
        catalogContainer.innerHTML = "<p style='color: #aaa; grid-column: 1 / -1; text-align: center; font-size: 1.2rem; margin-top: 40px;'>Nenhum filme ou série encontrado para esta busca.</p>"
        return
    }

    // Iterate over the response and create HTML elements
    filmes.forEach(filme => {
        const anchor = document.createElement("a")
        anchor.href = `/assistir/${filme.id}`
        anchor.style.textDecoration = "none"
        anchor.style.color = "inherit"

        const card = document.createElement("div")
        card.classList.add("movie-card")
        
        if (filme.is_new) {
            const badge = document.createElement("span")
            badge.classList.add("badge-new")
            badge.innerText = "Novo"
            card.appendChild(badge)
        }

        const img = document.createElement("img")
        img.src = filme.imagem || "https://image.tmdb.org/t/p/w500/rTh4K5uw9HypmpGslcKd4QfHl93.jpg"

        const h3 = document.createElement("h3")
        h3.innerText = filme.titulo

        const p = document.createElement("p")
        p.innerText = `${filme.categoria} • ${filme.ano}`

        card.appendChild(img)
        card.appendChild(h3)
        card.appendChild(p)

        anchor.appendChild(card)
        catalogContainer.appendChild(anchor)
    })
})