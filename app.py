import random
import string
import streamlit as st
from datetime import date
st.set_page_config(
    page_title="O Nosso Natal Adaptado!",
    page_icon="🎄",
    layout="wide")

data_conhecimento = date(2023, 4, 12)
dias_juntos = (date.today() - data_conhecimento).days
    
if "pontos" not in st.session_state:
    st.session_state.pontos = 0

if "jogos_concluidos" not in st.session_state:
    st.session_state.jogos_concluidos = []

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

nivel = (st.session_state.pontos // 50) + 1


st.markdown("""
<style>

.stApp {
    background-color: #FFF4F6;
}

h1 {
    color: #B85C7A;
    text-align: center;
}

h2, h3 {
    color: #C47791;
}

p {
    color: #79515F;
}

div.stButton > button {
    background-color: #E8A6BA;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px;
}

div.stButton > button:hover {
    background-color: #D47F9D;
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.sidebar.title("🎄 O Nosso Natal")
st.sidebar.write("Uma aventura feita com amor ❤️")

pagina = st.sidebar.radio(
    "Escolhe o teu destino:",
    [
        "🏠 Início",
        "🔎 Sopa de Letras",
        "💌 Cruzadex",
        "🟩 Wordle",
        "🎁 Surpresa Final"
    ]
)

st.sidebar.divider()

st.sidebar.metric("⭐ Pontos", st.session_state.pontos)
st.sidebar.metric("🏆 Nível", nivel)
st.sidebar.metric(
    "🎮 Jogos concluídos",
    f"{len(st.session_state.jogos_concluidos)}/3"
)


if pagina == "🏠 Início":

    st.title("♡ O Nosso Natal Adaptado! ♡")

    st.markdown(
        "<h3 style='text-align:center;'>"
        "Olá, princesa! 💗"
        "</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>"
        "Preparei uma aventura muito especial para ti..."
        "</p>",
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("💕 A nossa história")

    if dias_juntos is not None:
        st.metric(
            "Dias desde que nos conhecemos",
            f"{dias_juntos} dias"
        )
    else:
        st.info("O nosso contador está à espera da data especial ❤️")

    st.divider()

    st.subheader("🎮 Escolhe o teu desafio")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("## 🔎")
        st.markdown("### Sopa de Letras")
        st.write("Encontra palavras escondidas sobre nós!")

        st.button(
            "Em breve...",
            key="sopa_inicio",
            disabled=True
        )

    with col2:
        st.markdown("## 💌")
        st.markdown("### Cruzadex")
        st.write("Testa a tua memória sobre a nossa história!")

        st.button(
            "Em breve...",
            key="cruzadex_inicio",
            disabled=True
        )

    with col3:
        st.markdown("## 🟩")
        st.markdown("### Wordle")
        st.write("Descobre a palavra secreta!")

        st.button(
            "Em breve...",
            key="wordle_inicio",
            disabled=True
        )

    st.divider()

    st.subheader("💌 Uma mensagem para ti")

    st.write(
        "A minha aventura preferida é aquela "
        "que vivo contigo. ❤️"
    )

    st.caption("Feito com muito amor. 🎄")

elif pagina == "🔎 Sopa de Letras":

    st.title("🔎 A nossa Sopa de Letras")

    st.write(
        "Existem palavras escondidas sobre a nossa história. "
        "Será que consegues encontrar todas? 💗"
    )

    palavras = [
        "ABRIL",
        "GRECIA",
        "SORRISO",
        "HOGWARTS",
        "URSINHO",
        "MOXUXA",
        "DANCAR",
        "CABELO"
    ]

    tamanho = 11

    def criar_grelha():
        grelha = [["" for _ in range(tamanho)] for _ in range(tamanho)]

        direcoes = [
            (0, 1), (0, -1),
            (1, 0), (-1, 0),
            (1, 1), (1, -1),
            (-1, 1), (-1, -1)
        ]

        for palavra in palavras:
            colocada = False

            for tentativa in range(1000):
                linha = random.randrange(tamanho)
                coluna = random.randrange(tamanho)

                dl, dc = random.choice(direcoes)

                fim_linha = linha + (len(palavra) - 1) * dl
                fim_coluna = coluna + (len(palavra) - 1) * dc

                if not (
                    0 <= fim_linha < tamanho
                    and 0 <= fim_coluna < tamanho
                ):
                    continue

                posicoes = [
                    (linha + i * dl, coluna + i * dc)
                    for i in range(len(palavra))
                ]

                if all(
                    grelha[l][c] in ("", letra)
                    for (l, c), letra in zip(posicoes, palavra)
                ):
                    for (l, c), letra in zip(posicoes, palavra):
                        grelha[l][c] = letra

                    colocada = True
                    break

            if not colocada:
                raise RuntimeError("Não foi possível gerar a grelha.")

        for l in range(tamanho):
            for c in range(tamanho):
                if grelha[l][c] == "":
                    grelha[l][c] = random.choice(string.ascii_uppercase)

        return grelha

    if "sopa_grelha" not in st.session_state:
        st.session_state.sopa_grelha = criar_grelha()

    if "sopa_encontradas" not in st.session_state:
        st.session_state.sopa_encontradas = []

    encontradas = st.session_state.sopa_encontradas

    st.progress(len(encontradas) / len(palavras))    


    st.write(
        f"💗 Palavras encontradas: "
        f"{len(encontradas)}/{len(palavras)}")

    st.divider()
    
    st.subheader("🌸 Encontra as palavras")

    grelha = st.session_state.sopa_grelha

    texto_grelha = "     " + "  ".join(
        str(i + 1).zfill(2) for i in range(tamanho))

    for i, linha in enumerate(grelha):
        texto_grelha += (
            "\n" + str(i + 1).zfill(2) + "   "
            + "  ".join(linha))
    st.code(texto_grelha, language=None)

    st.caption(
        "As palavras podem estar na horizontal, vertical "
        "ou diagonal, nos dois sentidos.")

    st.divider()
    st.subheader("📝 Palavras para encontrar")

    col1, col2 = st.columns(2)

    with col1:
        for palavra in palavras[:4]:
            if palavra in encontradas:
                st.success("✓ " + palavra)
            else:
                st.write("♡ " + palavra)

    with col2:
        for palavra in palavras[4:]:
            if palavra in encontradas:
                st.success("✓ " + palavra)
            else:
                st.write("♡ " + palavra)

    st.divider()
    st.subheader("🔍 Seleciona uma palavra")

    st.write(
        "Escolhe a palavra que encontraste e indica "
        "a coordenada da primeira e da última letra.")

    palavra_escolhida = st.selectbox(
        "Que palavra encontraste?",
        palavras)

    st.caption(
        "Exemplo: linha 2, coluna 3 até linha 2, coluna 7.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Primeira letra**")

        linha_inicio = st.selectbox(
            "Linha inicial",
            range(1, tamanho + 1),
            key="sopa_li"
        )

        coluna_inicio = st.selectbox(
            "Coluna inicial",
            range(1, tamanho + 1),
            key="sopa_ci"
        )

    with col2:
        st.markdown("**Última letra**")

        linha_fim = st.selectbox(
            "Linha final",
            range(1, tamanho + 1),
            key="sopa_lf"
        )

        coluna_fim = st.selectbox(
            "Coluna final",
            range(1, tamanho + 1),
            key="sopa_cf"
        )

    if st.button("💗 Verificar palavra", use_container_width=True):

        if palavra_escolhida in encontradas:

            st.warning("Já encontraste essa palavra!")

        else:

            dl = linha_fim - linha_inicio
            dc = coluna_fim - coluna_inicio

            comprimento = len(palavra_escolhida)

            if max(abs(dl), abs(dc)) != comprimento - 1:
                st.error("As coordenadas não têm o comprimento correto!")

            elif dl != 0 and dc != 0 and abs(dl) != abs(dc):
                st.error("A palavra tem de estar numa linha reta!")

            else:

                passo_linha = 0 if dl == 0 else dl // abs(dl)
                passo_coluna = 0 if dc == 0 else dc // abs(dc)

                letras = ""

                for i in range(comprimento):

                    l = linha_inicio - 1 + i * passo_linha
                    c = coluna_inicio - 1 + i * passo_coluna

                    letras += grelha[l][c]

                if (
                    letras == palavra_escolhida
                    or letras[::-1] == palavra_escolhida
                ):

                    st.session_state.sopa_encontradas.append(
                        palavra_escolhida
                    )

                    st.session_state.pontos += 10

                    st.success(
                        f"ENCONTRASTE! ❤️ +10 pontos!"
                    )

                    st.rerun()

                else:

                    st.error(
                        "Ainda não é essa! Experimenta novamente. 💗")
                    
    if "ABRIL" in encontradas:
        st.info(
            "💌 Uma memória especial: foi em abril que "
            "as nossas histórias começaram a cruzar-se.")
    if "GRECIA" in encontradas:
        st.info(
            "Um dia vamos descobrir a Grécia juntas!")
    if "HOGWARTS" in encontradas:
        st.info(
            "⚡ Parece que recebeste uma carta de Hogwarts!")
    if "URSINHO" in encontradas:
        st.info("🧸 Há abraços que só consigo dar ao ursinho!")

    if "SORRISO" in encontradas:
        st.info("💕 Nunca deixes de sorrir. Tens um sorriso único!")

    if "MOXIXA" in encontradas:
        st.info("💗 Não consigo parar de chamar-te isto!")



    if len(encontradas) == len(palavras):

        st.balloons()

        st.success("CONSEGUISTE ENCONTRAR TODAS AS PALAVRAS!")

        st.header("És incrível! ❤️")

        if "Sopa de Letras" not in st.session_state.jogos_concluidos:

            st.session_state.jogos_concluidos.append("Sopa de Letras")

        st.write("Completaste o primeiro desafio da nossa aventura!")

        st.write("Ganhaste 80 pontos! 🎁")
    # Reiniciar jogo
    if st.button("🔄 Jogar novamente"):

        del st.session_state.sopa_grelha
        del st.session_state.sopa_encontradas

        st.rerun()       
        
        

            
#WORDLE INÍCIO
    
elif pagina == "🟩 Wordle":

    st.title("💗 Wordle - As Nossas Palavras")

    st.write(
        "Três palavras especiais. Três pequenas memórias. "
        "Consegues descobrir todas? ❤️")

    palavras_secretas = ["SUSHI", "BEIJO", "CARTA"]

    mensagens = {
        "SUSHI": "🍣 Uma memória deliciosa que faz parte de nós!",
        "BEIJO": "😘 Porque há momentos que valem mais do que mil palavras.",
        "CARTA": "💌 Algumas palavras conseguem chegar diretamente ao coração."}

    if "wordle_indice" not in st.session_state:
        st.session_state.wordle_indice = 0

    if "wordle_tentativas" not in st.session_state:
        st.session_state.wordle_tentativas = []

    if "wordle_pontos" not in st.session_state:
        st.session_state.wordle_pontos = 0

    if "wordle_concluidas" not in st.session_state:
        st.session_state.wordle_concluidas = []

    if "wordle_falhou" not in st.session_state:
        st.session_state.wordle_falhou = False

    indice = st.session_state.wordle_indice

    # FUNÇÃO PARA AVALIAR AS LETRAS
    def avaliar_palavra(tentativa, segredo):

        resultado = ["cinzento"] * 5
        letras_restantes = list(segredo)

        # Primeiro verificar letras certas
        for i in range(5):

            if tentativa[i] == segredo[i]:
                resultado[i] = "verde"
                letras_restantes[i] = None

        # Depois verificar letras existentes
        for i in range(5):

            if resultado[i] == "verde":
                continue

            if tentativa[i] in letras_restantes:
                resultado[i] = "amarelo"
                letras_restantes[
                    letras_restantes.index(tentativa[i])] = None

        return resultado

    # MOSTRAR PROGRESSO
    st.divider()

    st.subheader("🌸 O teu progresso")

    st.progress(len(st.session_state.wordle_concluidas) / 3)

    st.write(
        f"Palavras descobertas: "
        f"{len(st.session_state.wordle_concluidas)}/3")

    st.write(
        f"⭐ Pontos neste jogo: "
        f"{st.session_state.wordle_pontos}")

    st.divider()

    # VERIFICAR SE TERMINOU
    if indice >= 3:

        st.balloons()

        st.title("CONSEGUISTE! ❤️")

        st.success(
            "Descobriste as nossas três palavras especiais!")

        st.header("És a minha pessoa favorita. 💗")

        st.write(
            "Cada palavra guarda uma pequena parte da nossa história.")

        if st.button("🔄 Jogar novamente"):

            st.session_state.wordle_indice = 0
            st.session_state.wordle_tentativas = []
            st.session_state.wordle_pontos = 0
            st.session_state.wordle_concluidas = []
            st.session_state.wordle_falhou = False

            st.rerun()

    else:

        segredo = palavras_secretas[indice]

        st.subheader(
            f"💌 Desafio {indice + 1} de 3")

        st.write("Descobre a palavra de cinco letras!")

        st.caption(
            "Tens seis tentativas. Boa sorte, meu amor! 💕")

        # MOSTRAR AS TENTATIVAS ANTERIORES
        for tentativa, resultado in st.session_state.wordle_tentativas:

            colunas = st.columns(5)

            for i in range(5):

                cor = resultado[i]

                if cor == "verde":
                    fundo = "#6AAA64"
                elif cor == "amarelo":
                    fundo = "#C9B458"
                else:
                    fundo = "#787C7E"

                with colunas[i]:

                    st.markdown(
                        f"""
                        <div style="
                            background-color:{fundo};
                            color:white;
                            text-align:center;
                            padding:12px 2px;
                            border-radius:7px;
                            font-size:22px;
                            font-weight:bold;
                            margin-bottom:8px;
                        ">
                        {tentativa[i]}
                        </div>
                        """,
                        unsafe_allow_html=True)

        # ESPAÇOS DAS TENTATIVAS
        restantes = 6 - len(st.session_state.wordle_tentativas)

        for _ in range(restantes):
            colunas = st.columns(5)

            for coluna in colunas:
                coluna.markdown(
                    """
                    <div style="
                        border:2px solid #E8B8CA;
                        text-align:center;
                        padding:12px 2px;
                        border-radius:7px;
                        font-size:22px;
                        margin-bottom:8px;
                    ">
                    &nbsp;
                    </div>
                    """,
                    unsafe_allow_html=True)

        # INTRODUZIR PALAVRA
        if (
            len(st.session_state.wordle_tentativas) < 6
            and not st.session_state.wordle_falhou):

            with st.form("wordle_form", clear_on_submit=True):

                resposta = st.text_input(
                    "A tua palavra:",
                    max_chars=5,
                    placeholder="Escreve 5 letras...")

                submeter = st.form_submit_button(
                    "💗 Confirmar palavra",
                    use_container_width=True)

            if submeter:

                tentativa = resposta.strip().upper()

                if len(tentativa) != 5 or not tentativa.isalpha():

                    st.error("Tens de escrever exatamente 5 letras!")

                else:

                    resultado = avaliar_palavra(
                        tentativa,
                        segredo)

                    st.session_state.wordle_tentativas.append(
                        (tentativa, resultado))

                    if tentativa == segredo:

                        st.session_state.wordle_pontos += 20

                        st.session_state.wordle_concluidas.append(
                            segredo)

                        st.success("ACERTASTE! ❤️ +20 pontos!")

                        st.info(mensagens[segredo])

                        st.session_state.wordle_indice += 1
                        st.session_state.wordle_tentativas = []

                        st.rerun()

                    elif len(st.session_state.wordle_tentativas) == 6:

                        st.session_state.wordle_falhou = True

                    st.rerun()

        # SE ESGOTAR AS TENTATIVAS
        if st.session_state.wordle_falhou:

            st.warning(
                f"A palavra era {segredo}. Não desistas! ❤️")

            st.info(mensagens[segredo])

            if st.button("➡️ Próxima palavra"):

                st.session_state.wordle_indice += 1
                st.session_state.wordle_tentativas = []
                st.session_state.wordle_falhou = False

                st.rerun()

    st.divider()

    st.caption(
        "Feito com muito amor, especialmente para ti. ❤️")
    
#CRUZADEX INÍCIO    
elif pagina == "💌 Cruzadex":
    st.title("💌️ O Nosso Cruzadex ❤️")
    st.write("Um pequeno desafio com algumas das nossas histórias e piadas!")
    st.write("Descobre as 8 palavras através das pistas. Cada resposta certa vale 10 pontos. ❤️")

    palavras_cruzadex = [
        ("GLOSS", "Um objeto que não consegues sair de casa sem."),
        ("HALLACA", "A comida que queres fazer em todos os natais comigo."),
        ("CHICHITA", "O nome da parte do teu corpo que mais gosto."),
        ("OVO", "O que a tua cara me faz lembrar."),
        ("FILMES", "O teu hobby favorito."),
        ("PRAIA", "Onde te aleijei no verão :)"),
        ("ROBLOX", "O nosso jogo favorito."),
        ("DOZE", "O número mais importante.")
    ]

    # Posições das palavras na grelha
    posicoes = [
        ("PRAIA", 6, 2, "h"),
        ("ROBLOX", 6, 3, "v"),
        ("DOZE", 10, 2, "h"),
        ("CHICHITA", 1, 5, "v"),
        ("FILMES", 3, 4, "h"),
        ("HALLACA", 1, 0, "h"),
        ("GLOSS", 0, 9, "v"),
        ("OVO", 2, 9, "h")]

    if "cruzadex_resolvidas" not in st.session_state:
        st.session_state.cruzadex_resolvidas = []

    if "cruzadex_pontos" not in st.session_state:
        st.session_state.cruzadex_pontos = 0

    # Grelha do Cruzadex
    letras_grelha = {}
    numeros_grelha = {}

    for numero, (palavra, linha, coluna, direcao) in enumerate(posicoes, 1):
        numeros_grelha[(linha, coluna)] = numero

        for i, letra in enumerate(palavra):
            if direcao == "h":
                pos = (linha, coluna + i)
            else:
                pos = (linha + i, coluna)

            letras_grelha[pos] = letra

    # Criar grelha visual
    st.markdown("""
    <style>
    .cruzadex-grelha {
        display: grid;
        grid-template-columns: repeat(12, minmax(0, 1fr));
        gap: 3px;
        max-width: 520px;
        margin: 15px auto;
    }
    .cruzadex-casa {
        aspect-ratio: 1;
        background-color: #f7c9dc;
        border: 1px solid #d88eae;
        border-radius: 4px;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        font-size: clamp(12px, 3vw, 20px);
        font-weight: bold;
        color: #71344f;
    }
    .cruzadex-vazia {
        aspect-ratio: 1;
        background: transparent;
    }
    .cruzadex-numero {
        position: absolute;
        top: 1px;
        left: 3px;
        font-size: 8px;
        color: #71344f;
    }
    </style>
    """, unsafe_allow_html=True)

    respostas_certas = st.session_state.cruzadex_resolvidas

    letras_mostradas = {}
    for palavra, linha, coluna, direcao in posicoes:
        if palavra in respostas_certas:
            for i, letra in enumerate(palavra):
                if direcao == "h":
                    pos = (linha, coluna + i)
                else:
                    pos = (linha + i, coluna)
                letras_mostradas[pos] = letra

    html_grelha = '<div class="cruzadex-grelha">'

    for linha in range(11):
        for coluna in range(12):
            pos = (linha, coluna)

            if pos in letras_grelha:
                letra = letras_mostradas.get(pos, "")
                numero = numeros_grelha.get(pos, "")

                html_grelha += '<div class="cruzadex-casa">'

                if numero:
                    html_grelha += (
                        f'<span class="cruzadex-numero">{numero}</span>'
                    )

                html_grelha += letra + "</div>"
            else:
                html_grelha += '<div class="cruzadex-vazia"></div>'

    html_grelha += "</div>"

    st.markdown(html_grelha, unsafe_allow_html=True)

    st.caption("As letras aparecem na grelha à medida que descobres as palavras.")

    st.divider()
    st.subheader("🔍 Descobre as palavras")

    with st.form("form_cruzadex"):
        respostas = {}

        for numero, (palavra, pista) in enumerate(palavras_cruzadex, 1):
            if palavra in respostas_certas:
                st.success(f"{numero}. {pista} — {palavra}")
            else:
                respostas[palavra] = st.text_input(
                    f"{numero}. {pista}",
                    key=f"cruzadex_input_{palavra}",
                    max_chars=len(palavra)
                )

        verificar = st.form_submit_button(
            "❤️ Verificar respostas",
            use_container_width=True
        )

    if verificar:
        novas_respostas = []

        for palavra, resposta in respostas.items():
            resposta = resposta.strip().upper()

            if resposta == palavra and palavra not in respostas_certas:
                novas_respostas.append(palavra)

        if novas_respostas:
            st.session_state.cruzadex_resolvidas.extend(novas_respostas)
            pontos_ganhos = len(novas_respostas) * 10

            st.session_state.cruzadex_pontos += pontos_ganhos
            st.session_state.pontos = (
                st.session_state.get("pontos", 0) + pontos_ganhos)

            st.success(
                f"Boa! Acertaste {len(novas_respostas)} palavra(s) "
                f"e ganhaste {pontos_ganhos} pontos! ❤️")

        else:
            st.info("Ainda não há novas respostas certas. Tenta outra vez! 💗")

        st.rerun()

    st.divider()

    st.metric(
        "🏆 Pontos no Cruzadex",
        st.session_state.cruzadex_pontos)

    st.progress(
        len(st.session_state.cruzadex_resolvidas) / len(palavras_cruzadex))

    st.write(
        f"Palavras descobertas: "
        f"{len(st.session_state.cruzadex_resolvidas)} de 8")

    if len(st.session_state.cruzadex_resolvidas) == 8:
        st.balloons()
        st.success("CONSEGUISTE! ❤️")

        st.markdown("""
        ### 🎁 O nosso Cruzadex está completo!

        Afinal, sabes mesmo muito sobre nós as duas.
        Até as nossas piadas mais estranhas fazem parte
        da nossa história.

        Gosto muito de ti, Mariamocas ❤️
        """)

    if st.button("🔄 Recomeçar Cruzadex"):
        st.session_state.cruzadex_resolvidas = []
        st.session_state.cruzadex_pontos = 0

        for palavra, pista in palavras_cruzadex:
            chave = f"cruzadex_input_{palavra}"
            if chave in st.session_state:
                del st.session_state[chave]

        st.rerun()
    


elif pagina == "🎁 Surpresa Final":
    st.balloons()

    st.title("🎁 A TUA SURPRESA FINAL ❤️")

    st.markdown("---")

    st.markdown(
        "<h1 style='text-align: center; color: #c04f83;'>"
        "PARABÉNS, CAMPEÃ! 🏆</h1>",
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        "### 💗 Não podia estar mais orgulhosa de ti por teres completado os minijogos."
    )

    st.markdown(
        "### Faz-me lembrar o epic minigames do Roblox."
    )

    st.markdown(
        "### Acho que mereço uma prenda..."
    )

    st.markdown(
        "### por falar em minigames."
    )

    st.write("")
    st.write("")

    st.markdown(
        "<h1 style='text-align: center; color: #d63384;'>"
        "TU QUERES JOGAR ROBLOX COMIGO?</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h2 style='text-align: center; color: #c04f83;'>"
        "HEHEHEHHE 💗</h2>",
        unsafe_allow_html=True
    )

    st.write("")

    if st.button("SIMMMMM, QUERO JOGAR CONTIGO! 💗", use_container_width=True):
        st.balloons()
        st.success("MELHOR PRENDA DE NATAL DE SEMPRE!!! 🥹❤️")

    st.markdown("---")


    