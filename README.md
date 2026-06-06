# 🚀 Automação de Testes de API - ViaCEP

Este projeto é uma suíte de testes automatizados para a API pública do **ViaCEP**, desenvolvida com o objetivo de validar contratos de dados e comportamento do sistema em cenários de sucesso e falha (caminho feliz e caminho triste).

O projeto simula o mindset de um Engenheiro de QA, validando se as requisições de rede retornam as informações corretas e tratando variações de respostas de forma robusta.

## 🛠️ Tecnologias Utilizadas

* **Python 3** (Linguagem base)
* **Requests** (Biblioteca para consumo de APIs e requisições HTTP)
* **Git & GitHub** (Controle de versão e portfólio)

## 🧪 Cenários de Teste Automatizados

1. **Cenário 1 (Caminho Feliz):** Valida se um CEP existente (Avenida Paulista) retorna o `Status Code 200`, se o logradouro está correto e se nenhuma mensagem de erro oculta foi enviada.
2. **Cenário 2 (Caminho Triste):** Valida o comportamento da API ao receber um CEP inexistente. O teste garante que o sistema não quebre e valida de forma inteligente que nenhum dado de endereço falso foi exposto.

## 🚀 Como Executar o Projeto

Se quiser rodar este projeto localmente, siga os passos abaixo no seu terminal:

```bash
# 1. Clone o repositório
git clone [https://github.com/oliveirasilvapriscila21-design/projeto-teste-api-viacep.git](https://github.com/oliveirasilvapriscila21-design/projeto-teste-api-viacep.git)

# 2. Entre na pasta do projeto
cd projeto-teste-api-viacep

# 3. Crie e ative o ambiente virtual (Windows)
python -m venv venv
venv\Scripts\activate

# 4. Instale as dependências
pip install requests

# 5. Execute os testes
python test_viacep.py