# OSINT Username Tracker

Uma ferramenta simples e educacional de OSINT (Open Source Intelligence) escrita em Python para verificar a existência de um determinado nome de usuário (nickname) em diversas plataformas sociais e serviços online. 

Esta ferramenta funciona fazendo requisições HTTP para os perfis das plataformas e analisando o código de status da resposta para determinar se a conta existe.

## 🚀 Como usar

### Pré-requisitos
Certifique-se de ter o Python instalado na sua máquina (versão 3.6 ou superior).

### Instalação

1. Clone o repositório ou baixe os arquivos.
2. Navegue até o diretório do projeto:
   ```bash
   cd osint_tool
   ```
3. Instale as dependências necessárias usando o `pip`:
   ```bash
   pip install -r requirements.txt
   ```

### Execução

Para rodar a ferramenta, execute o script passando o nome de usuário que deseja pesquisar como argumento:

```bash
python osint_tool.py <nome_de_usuario>
```

**Exemplo:**
```bash
python osint_tool.py torvalds
```

## ⚠️ Aviso Legal
Este projeto foi criado estritamente para fins educacionais e de pesquisa. O desenvolvedor não se responsabiliza pelo uso indevido da ferramenta. Respeite os termos de serviço das plataformas alvo.
