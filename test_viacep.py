import requests

print("=== INICIANDO SUÍTE DE TESTES DA API VIACEP ===")

# ==========================================================
# CENÁRIO 1: CEP Válido (Caminho Feliz)
# ==========================================================
cep_valido = "01311200"
url_valida = f"https://viacep.com.br/ws/{cep_valido}/json/"

print(f"\n[Cenário 1] Testando CEP válido: {cep_valido}")
resposta_valida = requests.get(url_valida)
dados_validos = resposta_valida.json()

assert resposta_valida.status_code == 200, "Erro no Cenário 1: Status deveria ser 200"
assert dados_validos["logradouro"] == "Avenida Paulista", "Erro no Cenário 1: Logradouro incorreto"
# Garante que a chave 'erro' NÃO existe nos dados quando o CEP é válido
assert "erro" not in dados_validos, "Erro no Cenário 1: API retornou erro para um CEP válido"
print("✓ Cenário 1 passou com sucesso!")


# ==========================================================
# CENÁRIO 2: CEP Inexistente (Caminho Triste)
# ==========================================================
cep_invalido = "99999999"
url_invalida = f"https://viacep.com.br/ws/{cep_invalido}/json/"

print(f"\n[Cenário 2] Testando CEP inexistente: {cep_invalido}")
resposta_invalida = requests.get(url_invalida)
dados_invalidos = resposta_invalida.json()

# A API responde 200 OK porque a requisição de rede funcionou
assert resposta_invalida.status_code == 200, "Erro no Cenário 2: Status deveria ser 200"

# NOVA VALIDAÇÃO: Se o CEP não existe, os dados NÃO devem ter um logradouro válido
assert "logradouro" not in dados_invalidos, "Erro no Cenário 2: A API achou um logradouro para um CEP falso!"
print("✓ Cenário 2 passou com sucesso! A API não trouxe dados para o CEP falso.")