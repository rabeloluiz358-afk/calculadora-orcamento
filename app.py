import streamlit as st

st.title("🧱 Calculadora de Orçamento de Serviços")
st.write("Preencha os dados abaixo para calcular o valor do serviço.")

usuario = st.text_input("Nome do Cliente ou Profissional:")
nome_servico = st.text_input("Qual é o serviço (ex: Alvenaria, Pintura)?")

col1, col2 = st.columns(2)
with col1:
    valor_diaria = st.number_input("Valor da diária (R$):", min_value=0.0, step=10.0)
with col2:
    dias = st.number_input("Dias de trabalho:", min_value=1, step=1)

if st.button("Calcular Orçamento"):
    total = valor_diaria * dias
    st.divider()
    st.subheader(f"Resumo para: {usuario}")
    st.write(f"**Serviço:** {nome_servico}")
    st.write(f"**Valor Total:** R$ {total:.2f}")

    if total >= 1000:
        desconto = total * 0.10
        valor_final = total - desconto
        st.success(f"Ótimo fechamento! Com 10% de desconto à vista: R$ {valor_final:.2f}")
    else:
        st.info("Orçamento básico registrado (sem desconto).")
