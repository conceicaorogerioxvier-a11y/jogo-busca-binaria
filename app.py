import math
import random
import streamlit as st

st.set_page_config(page_title="[Nome do Projeto]", page_icon="🎯")

# Trava a tradução automática errada no navegador do celular
st.markdown('<meta name="google" content="notranslate">', unsafe_allow_html=True)

st.title("🎯 [Nome do Projeto]: Jogo da Busca Binária")
st.caption("Applet Educativo de Matemática e Pensamento Computacional")

st.sidebar.header("Configurações do Jogo")
minimo = st.sidebar.number_input("Menor número possível:", value=0, step=1)
maximo = st.sidebar.number_input("Maior número possível:", value=100, step=1)

def iniciar_jogo():
    if minimo >= maximo:
        st.sidebar.error("O mínimo deve ser menor que o máximo.")
        return
    st.session_state.numero_secreto = random.randint(minimo, maximo)
    tamanho = maximo - minimo + 1
    st.session_state.limite_ideal = math.ceil(math.log2(tamanho))
    st.session_state.tentativas = 0
    st.session_state.historico = []
    st.session_state.venceu = False
    st.session_state.min_atual = minimo
    st.session_state.max_atual = maximo

if "numero_secreto" not in st.session_state or st.sidebar.button("🔄 Novo Jogo"):
    iniciar_jogo()

if minimo >= maximo:
    st.warning("Ajuste o intervalo na barra lateral para começar.")
    st.stop()

st.info(
    f"Pensei em um número entre **{st.session_state.min_atual}** e **{st.session_state.max_atual}**. "
    f"Usando busca binária, o limite teórico é de **{st.session_state.limite_ideal} tentativas**."
)

col1, col2 = st.columns(2)
col1.metric("Tentativas usadas", st.session_state.tentativas)
col2.metric("Limite ideal (⌈log₂ N⌉)", st.session_state.limite_ideal)

if not st.session_state.venceu:
    with st.form("form_chute", clear_on_submit=True):
        chute = st.number_input(
            "Qual é o seu chute?",
            min_value=int(st.session_state.min_atual),
            max_value=int(st.session_state.max_atual),
            step=1,
        )
        enviar = st.form_submit_button("Chutar")

    if enviar:
        st.session_state.tentativas += 1
        secreto = st.session_state.numero_secreto

        if chute == secreto:
            st.session_state.venceu = True
            st.session_state.historico.append(f"✅ **{chute}** — Acertou!")
            st.rerun()
        elif chute < secreto:
            st.session_state.historico.append(f"⬆️ **{chute}** — Muito baixo! Tente um número maior.")
        else:
            st.session_state.historico.append(f"⬇️ **{chute}** — Muito alto! Tente um número menor.")

if st.session_state.venceu:
    t = st.session_state.tentativas
    lim = st.session_state.limite_ideal
    st.success(f"Você acertou o número **{st.session_state.numero_secreto}** em **{t}** tentativa(s)!")

    if t == 1:
        st.balloons()
        st.write("🏆 **Incrível! Acertou de primeira! Parabéns!**")
    elif t <= lim / 2:
        st.write("⚡ **Excelente! Muito rápido, bem abaixo do limite teórico!**")
    elif t <= lim:
        st.write(f"👏 **Parabéns! Você venceu dentro do limite da busca binária ({lim} tentativas).**")
    else:
        st.warning(f"⚠️ **Insatisfatório. Você ultrapassou o limite ideal de {lim} tentativas.**")

if st.session_state.historico:
    st.subheader("Histórico de chutes")
    for item in reversed(st.session_state.historico):
        st.write(item)

st.divider()
st.markdown("""
### 📌 Informações do Projeto
* **Projeto:** [Busca Binária]
* **Responsável:** [Rogério Xavier da Conceição]
* **Instituição / Disciplina:** [UFSC, Matemática]
* **Contato / Link:** [rxaville@gmail.com]
""")
