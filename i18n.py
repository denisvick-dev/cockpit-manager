"""Internacionalização: textos do jogo em pt-BR e en.

Uso:

    from i18n import t
    st.button(t("inicio.iniciar_carreira"))

Chaves faltantes caem no pt-BR (o idioma de origem do jogo) e, se nem lá
estiverem, devolvem a própria chave — nunca quebra a tela.

Os **valores internos** (menu, papéis, pneus) continuam em pt-BR: são chaves de
estado e de banco, não texto. Só o que o jogador lê passa por aqui.
"""

import streamlit as st

IDIOMAS = {"pt": "Português", "en": "English"}
IDIOMA_PADRAO = "pt"

TEXTOS = {
    "pt": {
        # navegação (barra lateral)
        "menu.escritorio": "🏠 Escritório",
        "menu.corrida": "🏁 Corrida",
        "menu.carro": "🔧 Carro & Investimentos",
        "menu.pilotos": "👨‍✈️ Pilotos & Contratos",
        "menu.motores": "⚙️ Motores",
        "menu.financas": "💰 Patrocinadores & Finanças",
        "menu.campeonato": "📊 Campeonato",
        "menu.hall": "🏆 Hall da Fama & Conquistas",
        "menu.save": "💾 Salvar / Carregar",
        "menu.ajuda": "❓ Como Jogar",
        "app.menu": "Menu",
        "app.idioma": "🌐 Idioma",
        "app.tema_claro": "☀️ Tema claro",
        "app.novo_jogo": "🆕 Novo jogo",
        "app.salvar_baixar": "💾 Salvar / Baixar save",
        "app.ir_corrida": "🏁 Ir para a corrida",
        "app.autosave_em_andamento": "💾 Auto-save: etapa {rodada} · {ano} · {modificado}",
        "app.autosave_comecando": "💾 O auto-save começa ao concluir a primeira etapa.",
        # tela inicial
        "inicio.titulo": "Cockpit Manager",
        "inicio.subtitulo": "Escolha a base de dados, a equipe e o tamanho do grid.",
        "inicio.db": "📚 Base de dados (DB)",
        "inicio.db_categoria": "Categoria",
        "inicio.db_ano": "Ano inicial",
        "inicio.db_equipes": "Equipes",
        "inicio.db_grid": "Pilotos no grid / Etapas",
        "inicio.temporada_historica": "📅 Temporada histórica",
        "inicio.seu_nome": "👤 Seu nome (gerente)",
        "inicio.seu_nome_ajuda": "Como no original: seu nome aparece no topo do Escritório.",
        "inicio.escolher_equipe": "🏁 Escolher uma equipe",
        "inicio.criar_equipe": "🆕 Criar minha equipe",
        "inicio.criar_db": "🛠️ Criar / editar DB",
        "inicio.carregar": "💾 Carregar save",
        "inicio.qtd_grid": "👥 Pilotos no grid (titulares)",
        "inicio.semente": "semente (aleatoriedade)",
        "inicio.iniciar_carreira": "🚥 Iniciar carreira",
        "inicio.nome_equipe": "Nome da equipe",
        "inicio.pais_sede": "País sede",
        "inicio.cor_carro": "Cor do carro",
        "inicio.perfil_projeto": "Perfil do projeto",
        "inicio.perfil_estreante": "🥾 Estreante pé-rapado",
        "inicio.perfil_investidor": "💼 Investidor sério",
        "inicio.perfil_montadora": "🏭 Projeto de montadora",
        "inicio.fundar_equipe": "🚥 Fundar equipe e iniciar",
        "inicio.continuar_slot": "🗂️ Continuar de um slot",
        "inicio.enviar_arquivo": "📥 Enviar um arquivo",
        "inicio.arquivo_save": "Arquivo de save (.json)",
        "inicio.carregar_save": "Carregar save",
        "inicio.sem_slots": "Nenhum slot salvo ainda — a tela **Salvar / Carregar** cria o primeiro.",
        "inicio.slot": "Slot",
        "inicio.continuar_carreira": "📂 Continuar esta carreira",
        "inicio.save_carregado": "Save carregado: temporada {ano}, etapa {etapa}.",
        "inicio.arquivo_invalido": "Arquivo inválido: {erro}",
        "inicio.bem_vindo": "Bem-vindo ao comando da {equipe}! Primeira parada: {gp}. Grid com {grid} pilotos.",
        "inicio.grid_natural": "Grid natural desta DB: {natural}.",
        "inicio.importancia_carro": "Importância do carro (%)",
        "inicio.calendario_completo": "Calendário completo (inclui etapas canceláveis da DB)",
        "inicio.sua_equipe": "Sua equipe para {ano}",
        # comparação de carreiras
        "cmp.titulo": "📊 Comparar carreiras",
        "cmp.sem_slots": "Salve mais de uma carreira para compará-las lado a lado.",
        "cmp.slot": "Slot",
        "cmp.equipe": "Equipe",
        "cmp.temporada": "Temporada",
        "cmp.etapa": "Etapa",
        "cmp.posicao": "Posição",
        "cmp.pontos": "Pontos",
        "cmp.caixa": "Caixa",
        "cmp.titulos": "Títulos",
        "cmp.melhor": "🏆 Melhor campanha: **{slot}** — {equipe}, P{posicao} com {pontos} pontos na temporada {ano}.",
    },
    "en": {
        "menu.escritorio": "🏠 Office",
        "menu.corrida": "🏁 Race",
        "menu.carro": "🔧 Car & Investments",
        "menu.pilotos": "👨‍✈️ Drivers & Contracts",
        "menu.motores": "⚙️ Engines",
        "menu.financas": "💰 Sponsors & Finances",
        "menu.campeonato": "📊 Championship",
        "menu.hall": "🏆 Hall of Fame & Trophies",
        "menu.save": "💾 Save / Load",
        "menu.ajuda": "❓ How to Play",
        "app.menu": "Menu",
        "app.idioma": "🌐 Language",
        "app.tema_claro": "☀️ Light theme",
        "app.novo_jogo": "🆕 New game",
        "app.salvar_baixar": "💾 Save / Download save",
        "app.ir_corrida": "🏁 Go to the race",
        "app.autosave_em_andamento": "💾 Auto-save: round {rodada} · {ano} · {modificado}",
        "app.autosave_comecando": "💾 Auto-save starts after the first round.",
        "inicio.titulo": "Cockpit Manager",
        "inicio.subtitulo": "Pick the database, your team and the grid size.",
        "inicio.db": "📚 Database (DB)",
        "inicio.db_categoria": "Category",
        "inicio.db_ano": "First year",
        "inicio.db_equipes": "Teams",
        "inicio.db_grid": "Grid drivers / Rounds",
        "inicio.temporada_historica": "📅 Historical season",
        "inicio.seu_nome": "👤 Your name (manager)",
        "inicio.seu_nome_ajuda": "Like the original: your name shows on top of the Office.",
        "inicio.escolher_equipe": "🏁 Pick a team",
        "inicio.criar_equipe": "🆕 Create my team",
        "inicio.criar_db": "🛠️ Create / edit DB",
        "inicio.carregar": "💾 Load save",
        "inicio.qtd_grid": "👥 Grid drivers (race seats)",
        "inicio.semente": "seed (randomness)",
        "inicio.iniciar_carreira": "🚥 Start career",
        "inicio.nome_equipe": "Team name",
        "inicio.pais_sede": "Home country",
        "inicio.cor_carro": "Car colour",
        "inicio.perfil_projeto": "Project profile",
        "inicio.perfil_estreante": "🥾 Shoestring rookie",
        "inicio.perfil_investidor": "💼 Serious investor",
        "inicio.perfil_montadora": "🏭 Manufacturer project",
        "inicio.fundar_equipe": "🚥 Found team and start",
        "inicio.continuar_slot": "🗂️ Continue from a slot",
        "inicio.enviar_arquivo": "📥 Upload a file",
        "inicio.arquivo_save": "Save file (.json)",
        "inicio.carregar_save": "Load save",
        "inicio.sem_slots": "No saved slots yet — the **Save / Load** screen creates the first one.",
        "inicio.slot": "Slot",
        "inicio.continuar_carreira": "📂 Continue this career",
        "inicio.save_carregado": "Save loaded: season {ano}, round {etapa}.",
        "inicio.arquivo_invalido": "Invalid file: {erro}",
        "inicio.bem_vindo": "Welcome to {equipe}! First stop: {gp}. Grid with {grid} drivers.",
        "inicio.grid_natural": "Natural grid for this DB: {natural}.",
        "inicio.importancia_carro": "Car importance (%)",
        "inicio.calendario_completo": "Full calendar (includes the DB's droppable rounds)",
        "inicio.sua_equipe": "Your team for {ano}",
        "cmp.titulo": "📊 Compare careers",
        "cmp.sem_slots": "Save more than one career to compare them side by side.",
        "cmp.slot": "Slot",
        "cmp.equipe": "Team",
        "cmp.temporada": "Season",
        "cmp.etapa": "Round",
        "cmp.posicao": "Position",
        "cmp.pontos": "Points",
        "cmp.caixa": "Cash",
        "cmp.titulos": "Titles",
        "cmp.melhor": "🏆 Best campaign: **{slot}** — {equipe}, P{posicao} with {pontos} points in {ano}.",
    },
}

# menu interno (pt-BR, usado como chave de estado) -> chave de tradução
CHAVES_MENU = {
    "🏠 Escritório": "menu.escritorio",
    "🏁 Corrida": "menu.corrida",
    "🔧 Carro & Investimentos": "menu.carro",
    "👨‍✈️ Pilotos & Contratos": "menu.pilotos",
    "⚙️ Motores": "menu.motores",
    "💰 Patrocinadores & Finanças": "menu.financas",
    "📊 Campeonato": "menu.campeonato",
    "🏆 Hall da Fama & Conquistas": "menu.hall",
    "💾 Salvar / Carregar": "menu.save",
    "❓ Como Jogar": "menu.ajuda",
}


# perfil do projeto (valor interno em pt-BR) -> chave de tradução
CHAVES_PERFIL = {
    "🥾 Estreante pé-rapado": "inicio.perfil_estreante",
    "💼 Investidor sério": "inicio.perfil_investidor",
    "🏭 Projeto de montadora": "inicio.perfil_montadora",
}


def rotulo_perfil(perfil: str) -> str:
    """Rótulo traduzido de um perfil de projeto (o valor interno continua em pt-BR)."""
    return t(CHAVES_PERFIL.get(perfil, perfil))


def idioma_atual() -> str:
    """Idioma escolhido pelo jogador (cai no padrão se a sessão não tiver)."""
    try:
        idioma = st.session_state.get("idioma", IDIOMA_PADRAO)
    except Exception:
        return IDIOMA_PADRAO
    return idioma if idioma in TEXTOS else IDIOMA_PADRAO


def t(chave: str, **kwargs) -> str:
    """Traduz `chave` no idioma atual, com fallback para o pt-BR e para a própria chave."""
    idioma = idioma_atual()
    texto = TEXTOS.get(idioma, {}).get(chave) or TEXTOS[IDIOMA_PADRAO].get(chave) or chave
    if not kwargs:
        return texto
    try:
        return texto.format(**kwargs)
    except (KeyError, IndexError):
        return texto


def rotulo_menu(menu: str) -> str:
    """Rótulo traduzido de um item do menu (o valor interno continua em pt-BR)."""
    return t(CHAVES_MENU.get(menu, menu))
