# Segurança — SpaceHub

Este documento resume as medidas de segurança implementadas no projeto **SpaceHub**.

## 1. Variáveis de Ambiente e Proteção de Credenciais
- As configurações de ligação ao SQL Server (`SPACEHUB_SERVER`, `SPACEHUB_DATABASE`, `SPACEHUB_DRIVER`) e a chave secreta da sessão/JWT (`SPACEHUB_SECRET`) são lidas através de variáveis de ambiente (`os.environ.get`) com suporte a `.env` local via `python-dotenv`[cite: 8, 11].
- Credenciais e dados sensíveis não ficam *hardcoded* no código nem são versionados no Git (`.env` está incluído no `.gitignore`, sendo fornecido `.env.example` como modelo)[cite: 8].

## 2. Hashing de Passwords com `bcrypt`
- As palavras-passe são encriptadas no *service* de utilizador com `bcrypt` (`rounds=12`), evitando algoritmos fracos ou hashing em texto simples na camada de apresentação[cite: 8].
- A verificação na autenticação utiliza `bcrypt.checkpw` comparando a password fornecida com o hash armazenado.

## 3. Autenticação Baseada em JWT
- Após a autenticação válida, é emitido um token JWT (`PyJWT`) contendo `login`, `perfil` e data de expiração (`exp`)[cite: 11].
- Cada pedido protegido valida a assinatura criptográfica e o prazo de validade do token antes de aceitar a sessão[cite: 11].

## 4. Controlo de Acessos Baseado em Perfis (RBAC)
- O acesso às funcionalidades é restringido consoante o `perfil` presente no token validado[cite: 10, 11]:
  - **Membro**: reserva de espaços.
  - **Secretaria**: gestão de membros e planos[cite: 10].
  - **Administrador**: acesso completo, incluindo relatórios e configurações[cite: 10]. 