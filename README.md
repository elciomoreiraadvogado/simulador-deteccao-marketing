# 🎯 Simulador de Detecção de Objetos Simples (Marketing)

Aplicação web desenvolvida em Python com **Streamlit** e **Pillow** para simular a identificação de objetos em imagens (**pessoa**, **carro**, **animal**) por meio de **regras determinísticas**, sem dependência de modelos pesados de deep learning.

🔗 **Acesse a aplicação online:** [https://simulador-deteccao-marketing.onrender.com](https://simulador-deteccao-marketing.onrender.com)

> *Nota: Como a aplicação está hospedada no plano gratuito do Render, o primeiro acesso após um período de inatividade pode levar cerca de 50 segundos para ativar o servidor.*

---

## 📌 Problemática
Uma equipe de marketing precisa validar rapidamente fluxos de triagem e classificação de imagens de campanha (identificando a presença de pessoas, carros ou animais) em um ambiente leve e acessível via navegador, antes de investir em modelos complexos de visão computacional.

## ⚙️ Como funciona (Regras de Simulação)
O sistema analisa metadados, dimensões, proporção, brilho/cores médias e palavras-chave no nome do arquivo enviado:
- **Pessoa:** verifica palavras-chave relacionadas a pessoas/retratos (`pessoa`, `person`, `retrato`, `portrait`, `modelo`, `equipe`) ou enquadramento vertical/médio (`proporção <= 1.15`) com iluminação equilibrada.
- **Carro:** verifica palavras-chave de veículos/vias (`carro`, `car`, `veiculo`, `auto`, `estrada`, `rua`, `bus`) ou formato horizontal amplo (`proporção >= 1.30`).
- **Animal:** verifica palavras-chave de animais/pets (`animal`, `pet`, `cachorro`, `gato`, `dog`, `cat`, `ave`) ou predominância de tons quentes/naturais na paleta da imagem.

## 🗂️ Estrutura do Projeto
- `app.py` — Interface web em Streamlit e lógica de simulação baseada em regras.
- `requirements.txt` — Dependências do projeto (`streamlit` e `pillow`).
- `README.md` — Documentação do projeto.

## 🚀 Como executar localmente
1. Clone este repositório:
   ```bash
   git clone https://github.com/elciomoreiraadvogado/simulador-deteccao-marketing.git
   cd simulador-deteccao-marketing
