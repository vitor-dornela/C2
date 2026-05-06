"""Script para verificar o estado atual do notebook pt6."""
import json

with open("trabalho_analise_pt6.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

# 1. Verificar titulo (nomes do grupo)
title = "".join(nb["cells"][0]["source"])
print("=== TITULO (primeiras 4 linhas) ===")
for line in nb["cells"][0]["source"][:6]:
    print(repr(line))

print()

# 2. Verificar IDs das primeiras 10 celulas
print("=== PRIMEIRAS 10 CELULAS ===")
for i, c in enumerate(nb["cells"][:10]):
    src_preview = c["source"][0][:60] if c["source"] else "(vazio)"
    print(f"  {i}: id={c.get('id', '?')} | {src_preview}")

print()

# 3. Verificar que step2-labelencoder-desc existe e está antes do step7
print("=== POSICAO DO LABELENCODER E STEP7 ===")
for i, c in enumerate(nb["cells"]):
    cid = c.get("id", "")
    if cid in ["step2-labelencoder-desc", "step7-title"]:
        print(f"  {i}: id={cid}")

print()

# 4. Verificar referências
print("=== REFERENCIAS ===")
for c in nb["cells"]:
    if c.get("id") == "references-title":
        for line in c["source"][:4]:
            print(repr(line))

print()

# 5. Verificar responsáveis
print("=== RESPONSAVEIS ===")
for c in nb["cells"]:
    for line in c.get("source", []):
        if "**Responsavel:**" in line or "**Responsável:**" in line:
            print(f"  {c.get('id', '?')}: {line.strip()}")

print("\nVerificacao completa!")
