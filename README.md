# 📊 Dashboard de Tráfego de Servidor em Tempo Real (Streamlit + Scapy)

Este projeto implementa um **dashboard web em tempo real** para monitorar o tráfego de rede de um servidor específico.  
A solução foi desenvolvida totalmente em **Python**, utilizando **Scapy** para captura de pacotes e **Streamlit** para visualização dos dados.

---

## 🚀 Funcionalidades

- Captura de pacotes de rede em **tempo real** da placa de rede do servidor.
- Agregação do tráfego em **janelas de 5 segundos**.
- Exibição em gráfico de barras:
  - **Entrada** e **Saída** por cliente (IP).
  - Drill down: **ao selecionar um cliente, mostra a divisão do tráfego por protocolo** (TCP, UDP, etc.).
- Interface web intuitiva feita com **Streamlit**.
- Código robusto com tratamento de erros para evitar travamentos.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- [Scapy](https://scapy.net/) → captura de pacotes.
- [Streamlit](https://streamlit.io/) → dashboard web.
- **Pandas** → manipulação de dados.
- **Matplotlib** → suporte a gráficos.
- **Pyftpdlib** (opcional) → para simular servidor FTP local.

---

## 📂 Estrutura do Projeto

```
dashboard-trafego/
│
├── app.py         # Código principal (captura + dashboard)
├── venv/          # Ambiente virtual (não precisa versionar no Git)
└── README.md      # Este arquivo
```

---

## ⚙️ Configuração do Ambiente

### 1. Pré-requisitos

- **Python 3.10+** instalado e no PATH.
- **Npcap** instalado no Windows (necessário para Scapy capturar pacotes).
- **VS Code ou terminal** com permissões de administrador (para captura de pacotes).
- Rede doméstica ou hotspot de celular para facilitar os testes (em redes de trabalho pode haver bloqueios).

### 2. Criar ambiente virtual

No diretório do projeto:

```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate   # Linux/Mac
```

### 3. Instalar dependências

```bash
pip install scapy streamlit pandas matplotlib pyftpdlib
```

---

## ▶️ Como Rodar

1. Descubra o IP local do servidor (seu PC):

```bash
ipconfig   # Windows
```

Exemplo: `192.168.0.10`

2. Edite o arquivo `app.py` e coloque o IP em:

```python
SERVER_IP = "192.168.0.10"
```

3. Rode o dashboard:

```bash
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

4. Acesse no navegador:

- No próprio PC: `http://localhost:8501`
- Em outro dispositivo da rede: `http://192.168.0.10:8501`

---

## 🧪 Como Testar

### Opção A – Testando no mesmo PC
Rode um servidor HTTP simples:

```bash
python -m http.server 8080
```

Depois, em outro terminal:

```bash
curl http://127.0.0.1:8080
```

O tráfego será exibido no dashboard.

---

### Opção B – Testando com celular/notebook
1. Certifique-se de que o PC e o celular estão na mesma rede (Wi-Fi ou hotspot).  
2. No PC, rode o servidor HTTP:  
   ```bash
   python -m http.server 8080
   ```
3. No celular, abra o navegador e acesse:  
   ```
   http://192.168.0.10:8080
   ```
4. O tráfego aparecerá no dashboard em tempo real.

---

### Opção C – Testando FTP (opcional)
No servidor:

```bash
python -m pyftpdlib -p 2121
```

Em outro dispositivo, conecte via `ftp://192.168.0.10:2121`.  
O tráfego FTP será capturado e exibido por protocolo.

---

## 📊 Dashboard

- **Gráfico principal:** mostra Entrada e Saída por cliente (IP).  
- **Drill down:** ao selecionar um IP no menu, exibe gráfico por protocolo (TCP, UDP, etc.).  

---

## 👨‍💻 Autores

Projeto desenvolvido por Rogeres Gabriel Paiva Matos - 2312130168  
