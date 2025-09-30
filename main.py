# app.py
import streamlit as st
import pandas as pd
import time
from scapy.all import sniff, IP
from collections import defaultdict
import threading

# --------------------------
# CONFIGURAÇÃO
# --------------------------
SERVER_IP = "COLOQUE_AQUI_O_SEU_IP"   # Ex: "192.168.0.10" ou "127.0.0.1" (substituir)
WINDOW_SECONDS = 5

# --------------------------
# VARIÁVEIS GLOBAIS
# --------------------------
traffic_data = []
current_window = defaultdict(lambda: {
    "in": 0,
    "out": 0,
    "protocols": defaultdict(lambda: {"in": 0, "out": 0})
})

# --------------------------
# FUNÇÃO PARA CAPTURAR PACOTES
# --------------------------
def process_packet(packet):
    try:
        if IP in packet:
            src = packet[IP].src
            dst = packet[IP].dst
            length = len(packet)
            proto = packet[IP].proto
            proto_name = {6: "TCP", 17: "UDP"}.get(proto, str(proto))

            if dst == SERVER_IP:  # tráfego de entrada
                current_window[src]["in"] += length
                current_window[src]["protocols"][proto_name]["in"] += length
            elif src == SERVER_IP:  # tráfego de saída
                current_window[dst]["out"] += length
                current_window[dst]["protocols"][proto_name]["out"] += length
    except Exception as e:
        # evita que erros de parsing parem a captura
        print("Erro process_packet:", e)

def capture_loop():
    while True:
        sniff(prn=process_packet, store=0, timeout=WINDOW_SECONDS)

# --------------------------
# INTERFACE STREAMLIT
# --------------------------
st.set_page_config(page_title="Dashboard de Tráfego", layout="wide")
st.title("📊 Dashboard de Tráfego do Servidor (Streamlit)")

# inicia thread de captura (daemon)
t = threading.Thread(target=capture_loop, daemon=True)
t.start()

placeholder = st.empty()

# loop principal de UI: atualiza a cada WINDOW_SECONDS
while True:
    time.sleep(WINDOW_SECONDS)  # espera a janela completar

    # DataFrame de tráfego por cliente
    df_clients = pd.DataFrame([
        {"IP": ip, "Entrada": stats["in"], "Saída": stats["out"]}
        for ip, stats in current_window.items()
    ])

    with placeholder.container():
        st.subheader("Tráfego por Cliente (últimos 5s)")
        if not df_clients.empty:
            st.bar_chart(df_clients.set_index("IP")[["Entrada", "Saída"]])

            # Drill Down: escolher cliente
            selected_ip = st.selectbox("🔍 Escolha um cliente para ver protocolos", df_clients["IP"])
            if selected_ip:
                proto_stats = current_window[selected_ip]["protocols"]
                df_proto = pd.DataFrame([
                    {"Protocolo": proto, "Entrada": v["in"], "Saída": v["out"]}
                    for proto, v in proto_stats.items()
                ])
                st.subheader(f"Detalhe por Protocolo - Cliente {selected_ip}")
                if not df_proto.empty:
                    st.bar_chart(df_proto.set_index("Protocolo")[["Entrada", "Saída"]])
                else:
                    st.write("Nenhum tráfego de protocolo capturado ainda.")
        else:
            st.write("Nenhum tráfego capturado nesta janela.")

    # limpa janela para próxima rodada
    current_window = defaultdict(lambda: {"in": 0, "out": 0, "protocols": defaultdict(lambda: {"in": 0, "out": 0})})
