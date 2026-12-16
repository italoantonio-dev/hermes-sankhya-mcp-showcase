# Hermes + Sankhya via MCP — estudo de caso sanitizado

> O modelo propõe a intenção. O backend decide a autorização. Nenhum SQL livre.

Estudo de caso público e sanitizado de integração de um agente corporativo
(Hermes) a ferramentas MCP relacionadas ao ERP Sankhya. Este repositório
demonstra **padrões de arquitetura** — não reproduz infraestrutura produtiva,
não contém credenciais, nomes de empresa/cliente, endereços internos nem
dados reais. Todos os exemplos são **[SINTÉTICO]**.

## O que está comprovado

- Descoberta e chamada de ferramentas MCP pelo Hermes (MCPs Enterprise e Pilot).
- Catálogo financeiro **fixo, agregado e somente leitura**, sem SQL arbitrário.
- Pesquisa em documentação e histórico; análise/validação **estática** de SQL.
- Candidato offline "ERP Explorer V1" com contratos, política de preflight e
  **11 testes aprovados** — **não implantado e sem acesso ao Oracle**.
- Números reportados em documentação de 15/12/2026: 11 ferramentas no MCP
  Enterprise e 7 no Pilot (não somar como funções únicas).

## O que NÃO está comprovado (e não é alegado)

- Acesso genérico/irrestrito ao ERP ou ao Oracle; execução livre de `SELECT`.
- Identidade individual e ACL por usuário/departamento ponta a ponta.
- Auditoria integral de consultas sensíveis; isolamento multiempresa homologado.
- Latência, volume, usuários ou ganho de produtividade em produção.

## Arquitetura (desenho lógico)

```mermaid
flowchart TD
    U[Usuário] --> UI[Interface] --> H[Hermes Agent]
    H --> MCP[MCP Gateway] --> AUTH[Autorização no backend]
    AUTH -->|permitido| CAT[Catálogo de operações aprovadas]
    AUTH -->|negado| DENY[Negação auditável]
    CAT --> ERP[Sankhya via integração autorizada]
    ERP --> MIN[Minimização / paginação / limites] --> H
```

A camada semântica (intenção + parâmetros → operação aprovada) é **proposta
documentada em evolução**, não implantação comprovada. Detalhes em
[docs/architecture.md](docs/architecture.md),
[docs/evidence.md](docs/evidence.md) e
[docs/threat-model.md](docs/threat-model.md).

## Demo sintética

```bash
python3 -m unittest discover -s tests -v
python3 demo/demo.py
```

A demo implementa, só com dados sintéticos: autorização por escopo e empresa,
catálogo de métricas aprovadas (sem SQL livre), limite de linhas e evento de
auditoria. É uma demonstração do padrão, não o sistema real.

## Princípios

1. Segurança não depende de prompt: o backend é a autoridade.
2. O modelo nunca recebe credenciais nem decide permissões.
3. Somente leitura, operações previamente aprovadas, binds e limites.
4. Negação também é auditável.
5. Evidência classificada: fato verificado, medido, reportado, proposta, lacuna.

## Autor

Italo Antonio Costa Felisbino — Analista de Sistemas (ERP Sankhya) e
Engenheiro de IA aplicada. https://italoantonio.com.br ·
https://github.com/italoantonio-dev

English version: [README.en.md](README.en.md)
