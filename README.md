# Download de Imagens IA com CPF

Script Python para baixar imagens de rostos gerados por inteligência artificial do site [this-person-does-not-exist.com](https://this-person-does-not-exist.com/en) e salvá-las com nomes baseados em CPFs válidos aleatórios.

## 📋 Requisitos

- Python 3.6 ou superior
- Biblioteca `requests`

## 🚀 Instalação

1. Clone ou baixe este repositório

2. Instale as dependências:
```bash
pip install requests
```

## 💻 Uso

Execute o script:
```bash
python3 download_images.py
```

O script solicitará a quantidade de imagens que você deseja baixar:
```
Quantas imagens deseja baixar? 10
```

As imagens serão salvas na pasta `imagens_ia/` com nomes no formato:
```
12345678901.jpg
98765432109.jpg
...
```

## 📁 Estrutura

```
.
├── download_images.py    # Script principal
├── README.md            # Este arquivo
└── imagens_ia/          # Pasta criada automaticamente com as imagens
```

## ⚙️ Funcionalidades

- ✅ Gera CPFs válidos aleatórios (com dígitos verificadores corretos)
- ✅ Baixa imagens em alta qualidade (HD otimizado para web)
- ✅ Cria pasta de destino automaticamente
- ✅ Exibe progresso do download
- ✅ Tratamento de erros robusto
- ✅ Headers customizados para simular navegador

## 📝 Exemplo de Saída

```
Quantas imagens deseja baixar? 5

Baixando 5 imagens para a pasta 'imagens_ia'...

✓ Imagem 1 baixada: 12345678901.jpg
✓ Imagem 2 baixada: 98765432109.jpg
✓ Imagem 3 baixada: 45678912345.jpg
✓ Imagem 4 baixada: 78945612378.jpg
✓ Imagem 5 baixada: 32165498732.jpg

==================================================
Concluído! 5/5 imagens baixadas com sucesso.
Imagens salvas em: /home/beck/imagens_ia
```

## ⚠️ Observações

- As imagens são rostos gerados por IA e não representam pessoas reais
- Os CPFs são gerados aleatoriamente apenas para nomenclatura dos arquivos
- Cada execução gera novos CPFs únicos
- As imagens são baixadas em formato JPEG otimizado

## 📄 Licença

Este script é fornecido "como está" para fins educacionais e de demonstração.
