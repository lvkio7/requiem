# requ1em // recon framework

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white) ![Dependências](https://img.shields.io/badge/depend%C3%AAncias-0-success) ![Uso](https://img.shields.io/badge/uso-educacional-red)

![requ1em](preview.png)

> there's a message in every silence

Framework de terminal em Python para **reconhecimento (recon) e análise
defensiva**. Reúne em um só menu as ferramentas básicas que um analista de
segurança usa no dia a dia: resolução de DNS, scan de portas, inspeção de
certificados, geração de hashes, análise de arquivos e mais.

Projeto de estudo desenvolvido durante o curso de Cyber Security.

---

## Aviso legal

Este software é para fins **educacionais** e para uso em **sistemas próprios**
ou com **autorização por escrito** do dono do alvo. Usar as ferramentas contra
sistemas de terceiros sem permissão é crime (Lei 12.737/2012 — "Lei Carolina
Dieckmann" — e art. 154-A do Código Penal). Você é o único responsável pelo uso.

---

## Instalação

### Opção 1: instalar como comando (recomendado)

```bash
pipx install git+https://github.com/lvkio7/requiem.git
```

Pronto: o comando passa a funcionar em **qualquer pasta**:

```bash
requiem      # ou requ1em
```

> **Não tem o pipx?** Instale uma vez só:
> - Linux / Mac: `python3 -m pip install --user pipx` e depois `python3 -m pipx ensurepath`
> - Windows: `py -m pip install --user pipx` e depois `py -m pipx ensurepath`
>
> Feche e abra o terminal de novo para o comando começar a funcionar.

Atualizar para a versão mais nova: `pipx upgrade requ1em` · Remover: `pipx uninstall requ1em`

### Opção 2: clonar e rodar direto

```bash
git clone https://github.com/lvkio7/requiem.git
cd requiem
python3 requiem.py
```

Não há dependências externas: tudo roda com a biblioteca padrão do Python 3.8+.

## Uso

Digite o número do módulo desejado e siga as instruções na tela.

---

## Módulos

| #  | Módulo            | O que faz                                              |
|----|-------------------|--------------------------------------------------------|
| 1  | Web Scanner       | Status HTTP e checagem de headers de segurança         |
| 2  | Domain / DNS      | Registros A e resolução reversa (PTR)                  |
| 3  | IP Lookup         | Geolocalização e provedor de um IP/domínio             |
| 4  | Subdomain Finder  | Descobre subdomínios comuns por resolução DNS          |
| 5  | Whois Lookup      | Dados de registro do domínio (protocolo WHOIS)         |
| 6  | SSL Inspector     | Detalhes do certificado TLS e dias até expirar         |
| 7  | Port Scanner      | Testa portas TCP comuns no alvo                        |
| 8  | Hash Toolkit      | Gera MD5/SHA1/SHA256/SHA512 e identifica o tipo        |
| 9  | Encoder / Decoder | base64, hex, URL e ROT13                               |
| 10 | File Scanner      | Hash, tamanho e entropia de Shannon de um arquivo      |
| 11 | Password Tools    | Gera senha forte e mede a força de uma senha           |
| 12 | Rename            | Renomeia arquivos de uma pasta em lote                 |

---

## Estrutura do projeto

```
requiem/
├── requiem.py            # ponto de entrada: banner, menu e dispatch
├── modulos/
│   ├── cores.py          # cores ANSI, banner e utilitários
│   ├── web_scanner.py
│   ├── dns_lookup.py
│   ├── ip_lookup.py
│   ├── subdomain.py
│   ├── whois_tool.py
│   ├── ssl_inspector.py
│   ├── port_scanner.py
│   ├── hash_toolkit.py
│   ├── encoder.py
│   ├── file_scanner.py
│   ├── password_tools.py
│   └── rename.py
├── requirements.txt
└── README.md
```

Cada módulo expõe uma função `run()` e é totalmente independente, o que facilita
adicionar novos: crie o arquivo em `modulos/`, com uma função `run()`, e registre
no dicionário `MODULOS` dentro de `requiem.py`.

---

## Roadmap (ideias)

- [ ] Banner grabber (identificar serviço/versão nas portas abertas)
- [ ] Scan de range de portas configurável
- [ ] Exportar resultados em `.txt` / `.json`
- [ ] Wordlist externa para o Subdomain Finder

---

Feito para estudo. Use com responsabilidade.

---

Feito por **Caio Santos** · [GitHub @lvkio7](https://github.com/lvkio7) · veja também o [lockout](https://github.com/lvkio7/lockout), detector de brute force em logs SSH.
