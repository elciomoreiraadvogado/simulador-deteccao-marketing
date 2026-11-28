import streamlit as st
from PIL import Image, ImageStat

st.set_page_config(page_title="Simulador de Detecção - Marketing", page_icon="🎯")

st.title("🎯 Simulador de Detecção de Objetos (Baseado em Regras)")
st.write(
    "Simulação leve para triagem de imagens de marketing (objetos simulados: **pessoa**, **carro**, **animal**)."
)

ALVOS_PADRAO = ["pessoa", "carro", "animal"]
alvos_selecionados = st.multiselect(
    "Selecione os objetos que deseja verificar:",
    options=ALVOS_PADRAO,
    default=ALVOS_PADRAO,
)

arquivo = st.file_uploader("Envie uma imagem (PNG, JPG, JPEG)", type=["png", "jpg", "jpeg"])


def simular_deteccao_por_regras(img: Image.Image, nome_arquivo: str, alvos: list[str]) -> dict:
    rgb = img.convert("RGB")
    largura, altura = rgb.size
    proporcao = largura / max(altura, 1)

    stat = ImageStat.Stat(rgb)
    r_medio, g_medio, b_medio = stat.mean
    brilho_medio = sum(stat.mean) / 3.0
    nome_lower = nome_arquivo.lower()

    resultados = {}

    for alvo in alvos:
        detectado = False
        motivo = ""
        confianca = 0.0

        if alvo == "pessoa":
            if any(k in nome_lower for k in ["pessoa", "person", "retrato", "portrait", "modelo", "equipe"]):
                detectado = True
                confianca = 0.88
                motivo = "Correspondência de palavra-chave no nome do arquivo."
            elif proporcao <= 1.15 and altura >= 300 and 50 <= brilho_medio <= 220:
                detectado = True
                confianca = 0.67
                motivo = f"Proporção compatível com enquadramento vertical/médio ({proporcao:.2f}) e iluminação equilibrada."
            else:
                motivo = "Proporção/iluminação não atenderam à regra de enquadramento de pessoa."

        elif alvo == "carro":
            if any(k in nome_lower for k in ["carro", "car", "veiculo", "auto", "estrada", "rua", "bus"]):
                detectado = True
                confianca = 0.90
                motivo = "Correspondência de palavra-chave no nome do arquivo."
            elif proporcao >= 1.30 and largura >= 500:
                detectado = True
                confianca = 0.71
                motivo = f"Formato panorâmico/horizontal ({proporcao:.2f}) típico de cenas externas/veículos."
            else:
                motivo = "Imagem não possui formato horizontal amplo o suficiente para a regra de carro."

        elif alvo == "animal":
            predomina_natural = (g_medio > b_medio * 1.05) or (r_medio > b_medio * 1.15 and brilho_medio < 180)
            if any(k in nome_lower for k in ["animal", "pet", "cachorro", "gato", "dog", "cat", "ave"]):
                detectado = True
                confianca = 0.89
                motivo = "Correspondência de palavra-chave no nome do arquivo."
            elif predomina_natural and min(largura, altura) >= 200:
                detectado = True
                confianca = 0.64
                motivo = "Paleta cromática com predominância de tons quentes/naturais."
            else:
                motivo = "Paleta de cores não corresponde à regra simulada de animal/ambiente natural."

        resultados[alvo] = {
            "detectado": detectado,
            "confianca": confianca,
            "motivo": motivo,
        }

    return {
        "dimensoes": f"{largura}x{altura}px",
        "proporcao": round(proporcao, 2),
        "brilho_medio": round(brilho_medio, 1),
        "resultados": resultados,
    }


if arquivo is not None:
    imagem = Image.open(arquivo)
    st.image(imagem, caption=f"Imagem carregada: {arquivo.name}", use_container_width=True)

    analise = simular_deteccao_por_regras(imagem, arquivo.name, alvos_selecionados)

    st.subheader("Métricas básicas da imagem")
    col1, col2, col3 = st.columns(3)
    col1.metric("Resolução", analise["dimensoes"])
    col2.metric("Proporção (L/A)", analise["proporcao"])
    col3.metric("Brilho médio", analise["brilho_medio"])

    st.subheader("Resultado da simulação")
    for objeto, info in analise["resultados"].items():
        if info["detectado"]:
            st.success(f"**{objeto.upper()}**: Detectado (confiança simulada: {info['confianca']:.0%}) — {info['motivo']}")
        else:
            st.info(f"**{objeto.upper()}**: Não detectado — {info['motivo']}")