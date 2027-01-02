# DOCUMENTAÇÃO DO PROJETO

> Registo dos objetivos, tecnologias, recursos de aprendizagem e planeamento do projeto académico.

---

## 1. Perfis de Estágio

Perfis de estágio escolhidos por ordem de preferência:

1. **Programação Front-End**
2. **Web Design**
3. **Programação Back-End**

---

## 2. Tecnologias a Estudar de Forma Autónoma

As seguintes tecnologias foram selecionadas para complementar os conhecimentos adquiridos ao longo do curso:

- **SQL:** Aprender a criar, consultar e gerir bases de dados.
- **Python:** Desenvolver competências de programação e adquirir conhecimentos de desenvolvimento Back-End.
- **Flask:** Aprender a desenvolver aplicações web com Python e estabelecer a comunicação entre o Back-End e a base de dados.

---

## 3. Cursos Online de Aprendizagem

### 3.1. Learn SQL — Codecademy

🔗 [Aceder ao curso](https://www.codecademy.com/learn/learn-sql)

Curso destinado à aprendizagem de bases de dados, permitindo adquirir conhecimentos sobre criação, consulta e gestão de informações através da linguagem SQL.

CURSO CONCLUÍDO

### 3.2. Learn Python 3 — Codecademy/Python for Programmers

🔗 [Aceder ao curso](https://www.codecademy.com/learn/learn-python-3)

Curso inicialmente escolhido para aprender os fundamentos da linguagem Python e desenvolver competências de programação.

**Nota sobre a aprendizagem:** Após iniciar o curso e realizar algumas atividades, verificou-se que a continuação dos conteúdos exigia uma subscrição paga. Por esse motivo, não foi possível continuar a aprendizagem através deste recurso.

Como alternativa, foi escolhido o curso **Python for Programmers**, também disponível na Codecademy, para dar continuidade aos estudos através de um percurso com acesso gratuito.

CURSO CONCLUÍDO

### 3.3. Python for Web Development with Flask — OpenPython

🔗 [Aceder ao curso](https://openpython.org/courses/python-flask-web-dev)

**Nota sobre a aprendizagem:** O curso foi concluído até ao limite dos conteúdos disponibilizados gratuitamente. Apesar de existirem algumas partes que exigiam uma subscrição paga, todos os conteúdos de acesso gratuito foram realizados, permitindo concluir a aprendizagem prevista dentro das possibilidades da plataforma.

CURSO CONCLUÍDO

### 3.4. Considerações sobre os Cursos

- **SQL:** Foi um curso bastante tranquilo e rápido de concluir. Como já tinha uma boa base nesta área, não houve grandes dificuldades em perceber os conteúdos nem em realizar as atividades propostas.
- **Python:** Também correu de forma tranquila. Como o curso inicial mais completo era pago, tive de mudar para uma alternativa gratuita que acabou por abordar apenas a parte mais inicial. Ainda assim, serviu para ganhar boas bases, mesmo sem avançar para conteúdos mais complexos.
- **Flask:** Foi a parte mais desafiante, por ser uma tecnologia diferente e algo que nunca tinha utilizado antes. Surgiram algumas dificuldades e ainda ficaram algumas dúvidas por esclarecer, mas deu para construir uma base inicial e perceber como funciona no geral.

---

## 4. Ideia de Projeto a Implementar

### Website para uma Barbearia

Desenvolvimento de um website para uma barbearia, com apresentação dos serviços disponíveis e respetivos preços.

O projeto pretende incluir as seguintes funcionalidades:

- Apresentação dos serviços e preços.
- Sistema de marcação de horários online.
- Registo de clientes.
- Consulta e gestão de marcações.
- Organização dos agendamentos da barbearia.

---

## 5. Conceção e Implementação do Projeto

O projeto irá integrar as tecnologias estudadas de forma autónoma com os conhecimentos adquiridos ao longo do curso.

### Tecnologias previstas

| Tecnologia | Função no projeto |
|---|---|
| HTML | Estrutura das páginas web |
| CSS | Estilização e apresentação visual |
| JavaScript | Interatividade e funcionalidades do Front-End |
| Python | Lógica de programação do Back-End |
| Flask | Desenvolvimento da aplicação web e comunicação entre componentes |
| SQL | Criação e gestão da base de dados |

### Objetivo final

Desenvolver um website funcional, intuitivo e responsivo, permitindo aos clientes consultar os serviços disponíveis, escolher horários e efetuar marcações online.

A plataforma deverá também permitir à barbearia gerir os serviços disponibilizados, os clientes registados e os respetivos agendamentos.

---

### Estado atual dos estudos

- **SQL:** Tecnologia selecionada para estudo. Concluído
- **Python:** Aprendizagem iniciada através da Codecademy. O curso inicial foi substituído pelo Python for Programmers devido à necessidade de subscrição paga do Learn Python 3. Concluído
- **Flask:** Curso selecionado para uma fase posterior da aprendizagem. Concluído

---

*Documento de acompanhamento e planeamento do projeto académico.*

## Como executar o projeto localmente

1. No XAMPP Control Panel, inicia o **MySQL**. Inicia também o **Apache** para aceder ao phpMyAdmin.
2. Abre `http://localhost/phpmyadmin`, seleciona **Importar** e escolhe `Projeto_Barbearia/database/schema.sql`. O script cria a base de dados `barbearia_db` e as tabelas necessárias.
3. No terminal, entra na pasta `Projeto_Barbearia` e instala as dependências:

   ```bash
   py -m pip install -r requirements.txt
   ```

   Se `py` não estiver disponível, usa `python -m pip install -r requirements.txt`.

4. Ainda dentro de `Projeto_Barbearia`, inicia o servidor:

   ```bash
   py app.py
   ```

   Em alternativa, usa `python app.py`. Depois abre [http://127.0.0.1:5000/](http://127.0.0.1:5000/) no navegador.