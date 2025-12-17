#!/usr/bin/env python3
"""
Script para baixar imagens de rostos gerados por IA do site this-person-does-not-exist.com
e salvar com nomes baseados em CPFs aleatórios.
"""

import requests
import random
import os
import time
from pathlib import Path


def gerar_cpf():
    """Gera um CPF válido aleatório"""
    def calcular_digito(digs):
        s = 0
        qtd = len(digs) + 1
        for i, dig in enumerate(digs):
            s += int(dig) * (qtd - i)
        resto = s % 11
        return 0 if resto < 2 else 11 - resto

    # Gera os 9 primeiros dígitos
    cpf = [random.randint(0, 9) for _ in range(9)]

    # Calcula os dois dígitos verificadores
    cpf.append(calcular_digito(cpf))
    cpf.append(calcular_digito(cpf))

    return ''.join(map(str, cpf))


def baixar_imagem(pasta_destino, numero_imagem):
    """Baixa uma imagem do site e salva com nome baseado em CPF"""
    base_url = "https://this-person-does-not-exist.com"

    try:
        # Headers para simular um navegador
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Referer': 'https://this-person-does-not-exist.com/'
        }

        # Primeiro, gera uma nova imagem
        params = {
            'time': int(time.time() * 1000),
            'type': 'female,male',
            'gender': 'all',
            'age': '12-80',
            'ethnicity': 'all'
        }

        new_response = requests.get(f"{base_url}/new",
                                   params=params,
                                   headers=headers,
                                   timeout=30)
        new_response.raise_for_status()

        # A resposta contém o caminho da imagem gerada
        data = new_response.json()
        image_path = data.get('src', '')

        if not image_path:
            print(f"✗ Erro: não foi possível obter o caminho da imagem")
            return False

        # Agora baixa a imagem
        image_url = f"{base_url}{image_path}"
        headers['Accept'] = 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8'

        response = requests.get(image_url,
                               headers=headers,
                               stream=True,
                               timeout=30)
        response.raise_for_status()

        # Gera CPF para o nome do arquivo
        cpf = gerar_cpf()
        nome_arquivo = f"{cpf}.jpg"
        caminho_completo = os.path.join(pasta_destino, nome_arquivo)

        # Verifica se recebeu uma imagem válida
        content_type = response.headers.get('Content-Type', '')
        if 'image' not in content_type:
            print(f"✗ Erro: resposta não é uma imagem (Content-Type: {content_type})")
            return False

        # Salva a imagem
        with open(caminho_completo, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:  # Verifica se o chunk não está vazio
                    f.write(chunk)

        print(f"✓ Imagem {numero_imagem} baixada: {nome_arquivo}")
        return True

    except Exception as e:
        print(f"✗ Erro ao baixar imagem {numero_imagem}: {e}")
        return False


def main():
    """Função principal"""
    # Configurações
    pasta_destino = "imagens_ia"
    quantidade = int(input("Quantas imagens deseja baixar? "))

    # Cria a pasta se não existir
    Path(pasta_destino).mkdir(exist_ok=True)

    print(f"\nBaixando {quantidade} imagens para a pasta '{pasta_destino}'...\n")

    # Baixa as imagens
    sucesso = 0
    for i in range(1, quantidade + 1):
        if baixar_imagem(pasta_destino, i):
            sucesso += 1

    print(f"\n{'='*50}")
    print(f"Concluído! {sucesso}/{quantidade} imagens baixadas com sucesso.")
    print(f"Imagens salvas em: {os.path.abspath(pasta_destino)}")


if __name__ == "__main__":
    main()
