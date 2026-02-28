# 🏛️ Herdeiros de Davi: Portal Interativo

Um portal web dinâmico desenvolvido para explorar a trajetória, virtudes e erros dos sucessores do Rei Davi. O projeto combina narrativa histórica, dados bíblicos em tempo real e gamificação através de um sistema de quiz e ranking.

## 🌟 Funcionalidades

- **Timeline Interativa**: Navegação visual pela vida de Amnom, Tamar, Absalão, Adonias e Salomão.
- **Integração com API Bíblica**: Consulta em tempo real de versículos específicos através da [Bible API](https://bible-api.com/).
- **Sistema de Quiz**: Desafios de tomada de decisão baseados nos dilemas enfrentados por Davi.
- **Ranking Global**: Tabela de classificação baseada na "Sabedoria" das escolhas dos usuários.
- **Autenticação**: Sistema completo de login e cadastro com criptografia de senhas.
- **Gráficos Dinâmicos**: Visualização do nível de afinidade e conexão de cada herdeiro com o trono.

## 🛠️ Tecnologias Utilizadas

- **Back-end**: Python 3.x com [Flask](https://flask.palletsprojects.com/)
- **Banco de Dados**: SQLite (com suporte pronto para migração para MySQL)
- **ORM**: SQLAlchemy
- **Segurança**: Flask-Bcrypt (Hash de senhas) e Flask-Login
- **Front-end**: HTML5, CSS3 (Design responsivo/Pergaminho) e JavaScript (ES6+)
- **Consumo de API**: Requests (Python) e Fetch API (JS)

## 🚀 Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/herdeiros-de-davi.git](https://github.com/seu-usuario/herdeiros-de-davi.git)
   cd herdeiros-de-davi

```

2. **Crie um ambiente virtual (opcional, mas recomendado):**
```bash
python -m venv venv
# No Windows:
venv\Scripts\activate

```


3. **Instale as dependências:**
```bash
pip install flask flask-sqlalchemy flask-login flask-bcrypt requests

```


4. **Inicie a aplicação:**
```bash
python app.py

```


5. **Acesse no navegador:**
`http://127.0.0.1:5000`

## 📂 Estrutura de Pastas

```text
├── app.py              # Cérebro da aplicação (Rotas e Modelos)
├── static/             # Arquivos estáticos
│   ├── css/            # Estilização (style.css)
│   └── js/             # Lógica do Front-end (main.js)
├── templates/          # Páginas HTML (Jinja2)
│   ├── index.html      # Página Principal
│   ├── quiz.html       # Sistema de perguntas
│   ├── ranking.html    # Classificação global
│   ├── login.html      # Acesso ao portal
│   └── cadastro.html   # Registro de novos reis
└── herdeiros.db        # Banco de dados local (SQLite)

```

## 📜 Licença

Este projeto foi desenvolvido para fins educacionais e históricos. Sinta-se à vontade para clonar e adaptar.

---

Desenvolvido com 💜 por [Seu Nome]
