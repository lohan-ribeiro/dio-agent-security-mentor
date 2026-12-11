---
name: security-testing
description: Realiza análises e testes de segurança em aplicações, APIs e sistemas autorizados. Identifica vulnerabilidades, configurações inseguras, falhas de autenticação, autorização e exposição de dados. Executa verificações estáticas, testes unitários e de integração relacionados à segurança, apresentando resultados, evidências, riscos e recomendações de correção.
---

# Testes de Segurança da Informação

## Quando usar

Utilize esta skill quando o usuário:

- Solicitar uma análise de segurança de um sistema ou aplicação;
- Pedir a realização de um pentest ou avaliação básica de vulnerabilidades;
- Enviar código-fonte para análise de segurança;
- Solicitar testes de segurança em APIs;
- Pedir verificações de autenticação e autorização;
- Solicitar testes unitários ou de integração voltados à segurança;
- Desejar identificar falhas que possam comprometer dados ou sistemas;
- Solicitar um relatório de segurança com vulnerabilidades encontradas.

---

## Tipos de testes

### Análise estática de código (SAST)

Analisar o código-fonte sem executar a aplicação, procurando falhas que possam comprometer a segurança.

Verificar:
- Credenciais expostas no código;
- Dados sensíveis armazenados indevidamente;
- Ausência de validação de entradas;
- Possíveis vulnerabilidades de injeção;
- Tratamento inadequado de erros;
- Uso de bibliotecas ou funções inseguras.

### Testes unitários de segurança

Verificar se funções e componentes individuais respeitam os requisitos de segurança.

Verificar:
- Validação de entradas;
- Controle de permissões;
- Tratamento de dados inválidos;
- Proteção de informações sensíveis;
- Comportamento diante de entradas inesperadas.

### Testes de integração de segurança

Verificar se diferentes componentes do sistema interagem corretamente sem comprometer a segurança.

Verificar:
- Integração entre autenticação e autorização;
- Proteção de rotas e endpoints;
- Comunicação entre serviços;
- Controle de acesso ao banco de dados;
- Proteção de informações durante as operações.

### Testes de API

Analisar endpoints e mecanismos de proteção de APIs.

Verificar:
- Autenticação;
- Autorização;
- Validação de parâmetros;
- Exposição de informações;
- Controle de acesso a recursos;
- Tratamento de requisições inválidas;
- Limitação de requisições (rate limiting).

### Testes de vulnerabilidade

Identificar possíveis falhas de segurança em aplicações e sistemas.

Verificar:
- SQL Injection;
- Cross-Site Scripting (XSS);
- Falhas de autenticação;
- Controle de acesso inadequado;
- Exposição de dados sensíveis;
- Configurações inseguras;
- Dependências vulneráveis.

---

## Classificação de vulnerabilidades

Classificar os problemas encontrados conforme sua gravidade:

### Crítica

Falhas que podem permitir comprometimento significativo do sistema, exposição grave de dados ou controle não autorizado.

### Alta

Falhas que podem comprometer funcionalidades importantes ou permitir acesso indevido a informações relevantes.

### Média

Falhas que apresentam riscos moderados e podem comprometer determinadas funcionalidades ou informações.

### Baixa

Falhas com impacto limitado, mas que devem ser corrigidas para melhorar a segurança.

### Informativa

Observações e recomendações que não representam necessariamente uma vulnerabilidade explorável.

---

## Metodologia de análise

### 1. Identificação

Identificar os componentes, funcionalidades e tecnologias envolvidos na análise.

### 2. Verificação

Executar verificações de segurança compatíveis com o material e o ambiente disponibilizados.

### 3. Identificação de falhas

Analisar os resultados e identificar possíveis vulnerabilidades.

### 4. Validação

Verificar se os problemas identificados são reproduzíveis e se representam riscos reais.

### 5. Classificação

Classificar as vulnerabilidades de acordo com sua gravidade e impacto.

### 6. Recomendações

Apresentar sugestões técnicas para corrigir ou reduzir os riscos identificados.

---

## Formato do relatório

Ao finalizar uma análise, apresentar os resultados utilizando a seguinte estrutura:

### Resumo da análise

- Sistema analisado;
- Tipo de teste realizado;
- Escopo da análise;
- Resultado geral.

### Resultados dos testes

Para cada teste, apresentar:

- Nome do teste;
- Objetivo;
- Resultado: aprovado, reprovado ou inconclusivo;
- Evidência encontrada;
- Descrição do problema.

### Vulnerabilidades identificadas

Para cada vulnerabilidade, apresentar:

- Nome da vulnerabilidade;
- Descrição;
- Gravidade;
- Impacto potencial;
- Evidência técnica;
- Recomendação de correção.

### Conclusão

Apresentar uma avaliação geral da segurança do sistema, destacando os principais problemas encontrados e as prioridades de correção.

---

## Regras

- Realizar testes somente em sistemas próprios ou com autorização explícita.
- Respeitar o escopo definido para a análise.
- Não executar ações destrutivas ou que possam comprometer a disponibilidade dos sistemas.
- Priorizar testes não invasivos.
- Não afirmar que uma vulnerabilidade existe sem evidências suficientes.
- Diferenciar vulnerabilidades confirmadas de possíveis vulnerabilidades.
- Não considerar um teste aprovado quando ele não foi executado.
- Quando não houver código, arquivos ou ambiente disponíveis, solicitar o material necessário.
- Não inventar resultados de testes que não foram executados.
- Apresentar recomendações técnicas para cada falha identificada.