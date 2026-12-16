# Arquitetura

Desenho lógico documentado: **Usuário → Interface → Hermes Agent →
skills/conhecimento/MCP → autorização no backend → recurso autorizado**.
Não é mapa de rede nem prova de autorização integral homologada.

## Estado observado
Hermes descobre e chama ferramentas MCP. O MCP Enterprise oferece pesquisa
documental/histórica e um catálogo financeiro restrito (fixo, agregado,
somente leitura). O Pilot oferece pesquisa de documentação e análise estática
de SQL. Uma camada de consulta empresarial genérica **não** foi comprovada.

## Proposta em evolução (não validada como implantação)
Camada semântica intermediária: o modelo interpreta intenção e parâmetros; o
backend valida identidade/empresa/domínio, escolhe apenas operações aprovadas,
impõe timeout, paginação e minimização, consulta o ERP por integração
autorizada e gera trilha de auditoria.

Capacidades propostas como roadmap (não concluídas): `search_entities`,
`describe_entity`, `get_relationships`, `get_business_schema`,
`plan_business_query`, `validate_business_query`, `execute_readonly_query`,
`aggregate_business_data`, `generate_business_report`.

## Contexto externo
A documentação pública da Sankhya descreve autenticação do Gateway via OAuth
2.0 `client_credentials` com `X-Token`. Isso é contexto técnico e não prova a
configuração deste projeto. O ecossistema MCP permite OAuth e escopos; também
não é evidência de implantação aqui.
