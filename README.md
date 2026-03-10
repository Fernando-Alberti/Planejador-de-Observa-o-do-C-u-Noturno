# Dados para Observação do Céu

Este projeto em **Python** coleta e organiza informações importantes para **planejamento de observações astronômicas**.

O programa utiliza dados meteorológicos da **API Open-Meteo** e cálculos astronômicos da biblioteca **Astral** para gerar informações sobre **condições do céu e da Lua**, que podem influenciar a qualidade da observação do céu noturno.

O usuário informa a **latitude e longitude da localização**, e o script retorna dados úteis para avaliar **como estará o céu durante a noite**.

---

#  Informações fornecidas

O programa gera dados sobre:

### Condições do céu

* Cobertura de nuvens baixas
* Cobertura de nuvens médias
* Cobertura de nuvens altas
* Visibilidade atmosférica

Esses fatores ajudam a estimar **se o céu estará limpo o suficiente para observação astronômica**.

### Informações da Lua

* Fase da Lua
* Horário de **nascer da Lua**
* Horário de **pôr da Lua**

A Lua influencia diretamente na observação astronômica, pois sua luminosidade pode dificultar a visualização de **objetos fracos do céu profundo**.

---

# Funcionalidades

* Consulta de **dados meteorológicos horários**
* Organização dos dados usando **Pandas DataFrame**
* Identificação automática da **fase da Lua**
* Cálculo do **nascer da Lua**
* Cálculo do **pôr da Lua**
* Conversão correta de **fuso horário**
* Filtragem dos **dados do dia atual**

---

# Tecnologias utilizadas

* **Python**
* **Pandas**
* **Open-Meteo API**
* **Astral**
* **Requests Cache**
* **Retry Requests**
* **Pytz**

---

# Instalação

Clone o repositório:

git clone https://github.com/seu-usuario/dados-observacao-ceu.git
cd dados-observacao-ceu

Instale as dependências:

pip install openmeteo-requests pandas requests-cache retry-requests astral pytz
---

# Como executar

Execute o script:

python dados_observacao_ceu.py

O programa solicitará a localização:

Digite a latitude de sua cidade:
Digite a longitude de sua cidade:

Exemplo:

Digite a latitude de sua cidade: -25.09
Digite a longitude de sua cidade: -50.16

Depois disso, o sistema exibirá:

* dados meteorológicos horários
* fase da Lua
* horário de nascer da Lua
* horário de pôr da Lua

---

# Variáveis meteorológicas utilizadas

| Variável         | Descrição                  |
| ---------------- | -------------------------- |
| cloud_cover_low  | Cobertura de nuvens baixas |
| cloud_cover_mid  | Cobertura de nuvens médias |
| cloud_cover_high | Cobertura de nuvens altas  |
| visibility       | Visibilidade atmosférica   |

Essas variáveis ajudam a estimar **a qualidade do céu para observação astronômica**.

---

# Fases da Lua

O script calcula a fase da Lua com base na biblioteca **Astral**.

| Intervalo   | Fase      |
| ----------- | --------- |
| < 1         | Lua Nova  |
| 1 – 7.4     | Crescente |
| 7.4 – 14.8  | Lua Cheia |
| 14.8 – 22.1 | Minguante |
| > 22.1      | Lua Nova  |

Para **observação de objetos de céu profundo**, a **Lua Nova** é geralmente a melhor condição.

---

# Possíveis melhorias

* Calcular **pôr do Sol e nascer do Sol**
* Calcular **crepúsculo astronômico**
* Identificar **planetas visíveis**
* Criar **índice de qualidade do céu**
* Gerar **gráficos das condições do céu**
* Exportar os dados para **CSV ou Excel**

---

# API utilizada

Open-Meteo
https://open-meteo.com/

---

# Autor

Projeto desenvolvido para **planejamento de observações astronômicas e estudo de programação científica em Python**.
