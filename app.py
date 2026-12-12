"""
Carteirinha digital · Faculdade Sócrates (PROTÓTIPO)

Protótipo de demonstração. Os dados são fictícios e a carteirinha
mostra a marca d'água "PROTÓTIPO · SEM VALIDADE" de forma fixa.

Estrutura:
  app.py               -> este arquivo (Streamlit: dados de teste + exibição)
  ui/app_ui.html       -> interface completa (carteirinha, notas, frequência, QR)
  ui/qr.js             -> gerador de QR Code (MIT, Kazuhiko Arase)
  dados/alunos.json    -> alunos de teste (edite aqui ou pelo painel lateral)
  img/avatar_*.png     -> fotos de exemplo
  logo.png             -> logo da faculdade (opcional)
"""
import base64
import copy
import json
from io import BytesIO
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image

BASE = Path(__file__).parent
ARQ_DADOS = BASE / "dados" / "alunos.json"
ARQ_UI = BASE / "ui" / "app_ui.html"
ARQ_QR = BASE / "ui" / "qr.js"
ARQ_LOGO = BASE / "logo.png"

st.set_page_config(
    page_title="Carteirinha digital · Protótipo",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Esconde o "chrome" do Streamlit para a interface ocupar a tela toda
st.markdown(
    """
    <style>
      #MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {visibility:hidden;height:0}
      header[data-testid="stHeader"] {background:transparent; pointer-events:none}
      header[data-testid="stHeader"] button {pointer-events:auto}
      .block-container {padding:0 !important; max-width:100% !important}
      [data-testid="stAppViewContainer"] {background:#F1F3FA}
      iframe {display:block; border:0; height:100vh !important; height:100dvh !important}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------- Dados ----------------
@st.cache_data
def carregar_padrao() -> dict:
    return json.loads(ARQ_DADOS.read_text(encoding="utf-8"))


def para_data_uri(caminho: str) -> str:
    """Converte um arquivo de imagem do repositório em data URI."""
    if not caminho or caminho.startswith("data:"):
        return caminho or ""
    p = BASE / caminho
    if not p.exists():
        return ""
    tipo = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{tipo};base64,{base64.b64encode(p.read_bytes()).decode()}"


def foto_enviada_para_uri(arquivo) -> str:
    """Reduz a foto enviada (máx. 480 px) e converte em data URI JPEG."""
    img = Image.open(arquivo).convert("RGB")
    img.thumbnail((480, 640))
    buf = BytesIO()
    img.save(buf, format="JPEG", quality=85)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


if "dados" not in st.session_state:
    st.session_state.dados = copy.deepcopy(carregar_padrao())
if "abrir" not in st.session_state:
    st.session_state.abrir = ""

dados = st.session_state.dados
alunos = dados["alunos"]

# ---------------- Painel lateral: dados de teste ----------------
with st.sidebar:
    st.subheader("Dados de teste")
    st.caption(
        "Preencha para a demonstração. A carteirinha sempre mostra "
        "“PROTÓTIPO · SEM VALIDADE”. Os dados ficam só nesta sessão."
    )

    dados["senha_teste"] = (
        st.text_input("Senha de teste (todos os alunos)", dados.get("senha_teste", "1234")).strip()
        or "1234"
    )

    if alunos:
        i = st.selectbox(
            "Aluno",
            range(len(alunos)),
            format_func=lambda k: alunos[k]["nome"],
        )
        a = alunos[i]
        with st.form(f"form_{i}"):
            nome = st.text_input("Nome", a["nome"], key=f"nome_{i}")
            curso = st.text_input("Curso", a["curso"], key=f"curso_{i}")
            c1, c2 = st.columns(2)
            matricula = c1.text_input("Matrícula", a["matricula"], key=f"mat_{i}")
            validade = c2.text_input("Validade", a["validade"], key=f"val_{i}")
            periodo = c1.text_input("Período", a.get("periodo", ""), key=f"per_{i}")
            turno = c2.text_input("Turno", a.get("turno", ""), key=f"tur_{i}")
            ingresso = c1.text_input("Ingresso", a.get("ingresso", ""), key=f"ing_{i}")
            nascimento = c2.text_input("Nascimento", a.get("nascimento", ""), key=f"nas_{i}")
            cidade = st.text_input("Cidade", a.get("cidade", ""), key=f"cid_{i}")
            st.text_input(
                "CPF",
                "000.000.000-00",
                disabled=True,
                key=f"cpf_{i}",
                help="No protótipo o CPF fica sempre zerado.",
            )
            foto = st.file_uploader(
                "Foto (opcional)", type=["png", "jpg", "jpeg", "webp"], key=f"foto_{i}"
            )
            if st.form_submit_button("Salvar e abrir carteirinha", use_container_width=True):
                a.update(
                    nome=nome.strip() or a["nome"],
                    curso=curso.strip(),
                    matricula=matricula.strip(),
                    validade=validade.strip(),
                    periodo=periodo.strip(),
                    turno=turno.strip(),
                    ingresso=ingresso.strip(),
                    nascimento=nascimento.strip(),
                    cidade=cidade.strip(),
                    cpf="000.000.000-00",
                )
                if foto is not None:
                    a["foto"] = foto_enviada_para_uri(foto)
                st.session_state.abrir = str(i)
                st.success("Dados salvos.")

    if st.button("Restaurar alunos de exemplo", use_container_width=True):
        st.session_state.dados = copy.deepcopy(carregar_padrao())
        st.session_state.abrir = ""
        st.rerun()

    st.download_button(
        "Baixar dados (alunos.json)",
        data=json.dumps(
            {**dados, "alunos": [{**x, "foto": x["foto"] if not x["foto"].startswith("data:") else ""} for x in alunos]},
            ensure_ascii=False,
            indent=2,
        ),
        file_name="alunos.json",
        mime="application/json",
        use_container_width=True,
    )

# ---------------- Interface ----------------
dados_ui = copy.deepcopy(dados)
for x in dados_ui["alunos"]:
    x["cpf"] = "000.000.000-00"  # fixo no protótipo
    x["foto"] = para_data_uri(x.get("foto", ""))

html = (
    ARQ_UI.read_text(encoding="utf-8")
    .replace("/*__QRLIB__*/", ARQ_QR.read_text(encoding="utf-8"))
    .replace("__DATA__", json.dumps(dados_ui, ensure_ascii=False).replace("</", "<\\/"))
    .replace("__LOGO__", para_data_uri("logo.png") if ARQ_LOGO.exists() else "")
    .replace("__ABRIR__", st.session_state.abrir)
)

components.html(html, height=900, scrolling=False)
