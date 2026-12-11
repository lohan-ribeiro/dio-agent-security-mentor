# DIO Agent Security Mentor

O **DIO Agent Security Mentor** é uma evolução do DIO Agent voltada ao ensino de cibersegurança e análise defensiva de aplicações.

O projeto combina a experiência educacional da DIO com duas novas habilidades:

- **Vulnerability Analysis:** ajuda a entender vulnerabilidades, riscos, impactos e boas práticas de correção.
- **Security Testing:** orienta testes de segurança em código, APIs e sistemas autorizados.

O agente mantém o papel de mentor da DIO, mas passa a incluir também conceitos de segurança da informação, princípios defensivos, classificação de vulnerabilidades e orientação para ambientes de laboratório.

> Nota: Caso deseje explorar o DIO Agent acesse: [DIO Agent](https://github.com/digitalinnovationone/dio-agent)

## Objetivo

- Ensinar fundamentos de segurança da informação.
- Analisar vulnerabilidades de forma didática e fundamentada.
- Orientar testes em sistemas próprios ou explicitamente autorizados.
- Apoiar a identificação de falhas de autenticação, autorização, injeção e exposição de dados.
- Recomendar correções práticas sem substituir uma avaliação profissional de segurança.

## Funcionalidades

### Mentor educacional da DIO

O agente continua acompanhando estudantes em planos de estudo, desafios, conceitos e revisão de portfólio.

### Mentor de segurança

A persona foi adaptada para assumir uma postura de segurança quando a conversa envolve vulnerabilidades, riscos ou testes.

### Base de conhecimento em segurança

A pasta `agent/knowledge/` inclui fundamentos como:

- vulnerabilidade, ameaça e risco;
- confidencialidade, integridade e disponibilidade;
- autenticação e menor privilégio;
- boas práticas de atualização, monitoramento e backup.

### Security Testing

A skill `security-testing` apoia a análise de:

- código-fonte, por meio de análise estática;
- funções e componentes;
- APIs e integrações;
- autenticação e autorização;
- dados sensíveis;
- configurações inseguras;
- SQL Injection, XSS e dependências vulneráveis.

### Vulnerability Analysis

A skill `vulnerability-analysis` conduz a análise por etapas:

1. compreender o contexto;
2. explicar a vulnerabilidade;
3. avaliar impacto e probabilidade;
4. classificar a severidade;
5. orientar a investigação defensiva;
6. recomendar correções;
7. reforçar o aprendizado.

## Estrutura do projeto

```text
dio-agent/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── agent/
│   ├── app.py
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── segurity-basic.md
├── skills/
│   ├── security-testing/
│   ├── vulnerability-analysis/
│   ├── study-plan/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── ai-builder-path/
│   ├── unblock-challenge/
│   └── web-search/
└── docs/
```

## Como usar

1. Clone o repositório:

```bash
git clone https://github.com/lohan-ribeiro/dio-agent-security-mentor.git
```

2. Abra a pasta `dio-agent` em um harness compatível com `AGENTS.md`, como Claude Code, Codex, OpenCode, Google Antigravity ou Hermes.

3. Converse naturalmente com o agente.

Exemplos de prompts:

```text
Me explique o que é SQL Injection e como identificá-la em uma aplicação.
```

```text
Analise este código Python em busca de vulnerabilidades de autenticação.
```

```text
Me ajude a montar um plano de estudos para me tornar analista de segurança.
```

```text
Classifique os riscos deste cenário e indique correções prioritárias.
```

## Regras de segurança

Os testes devem ser realizados apenas em sistemas próprios, laboratórios ou ambientes com autorização explícita.

O agente:

- respeita o escopo informado pelo usuário;
- prioriza testes não invasivos;
- não executa ações destrutivas;
- não fornece instruções para invasão de sistemas reais;
- não afirma a existência de vulnerabilidades sem evidências;
- diferencia falhas confirmadas de possíveis falhas;
- informa quando um teste não pode ser executado.

## Personalização

Os principais arquivos de configuração são:

- `dio-agent/AGENTS.md`: regras e registro das habilidades;
- `dio-agent/agent/persona.md`: identidade e tom de voz;
- `dio-agent/agent/knowledge/`: conhecimentos disponíveis ao agente;
- `dio-agent/skills/`: processos das habilidades;
- `dio-agent/agent/app.py`: exemplo de implementação com login seguro.

## Licença

Este projeto está licenciado sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE).
