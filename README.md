# 📊 Dashboard Interativo com Streamlit

Este projeto é um dashboard interativo desenvolvido com [Streamlit](https://streamlit.io/), ideal para visualização e análise de dados de forma dinâmica e personalizável.

---

## 📁 Estrutura do Projeto

```
├── app.py              # Código principal do dashboard
├── requirements.txt    # Dependências do projeto
├── README.md           # Documentação
└── data/               # (opcional) dados locais
```

---

## ⚙️ Como Executar

1. **Crie e ative um ambiente virtual**

   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   ```

2. **Instale as dependências**

   ```bash
   pip install -r requirements.txt
   ```

3. **Execute o dashboard**

   ```bash
   streamlit run app.py
   ```

---

## ▶️ Como Funciona

- Ao iniciar, o dashboard carrega um DataFrame a partir de uma URL.
- O usuário pode fazer seleções na barra lateral para filtrar os dados.
- Métricas e gráficos são gerados automaticamente com base nas configurações escolhidas.
- O layout se adapta dinamicamente ao número de colunas definido pelo usuário.
- Para customizar ou adicionar novos gráficos, basta editar o arquivo `app.py` seguindo o padrão das funções existentes.

---

## ✨ Personalização

Quer adicionar novos gráficos ou métricas?  
Explore o código em `app.py` e siga a estrutura das funções existentes para expandir o dashboard conforme suas necessidades.

---

## 📦 Requisitos

- Python 3.7+
- Streamlit
- Pandas
- Outros pacotes listados em `requirements.txt`

---

## 📬 Contribuições

Sinta-se à vontade para abrir issues ou enviar pull requests com melhorias, correções ou novas funcionalidades!

---

## 📝 Licença

Este projeto está licenciado sob os termos da [MIT License](LICENSE), permitindo uso, modificação e distribuição livre.

---
