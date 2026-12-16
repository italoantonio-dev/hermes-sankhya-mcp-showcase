# Modelo de ameaças (resumo)

Ativos: dados do ERP, credenciais de integração, identidade do usuário.
Ameaças: prompt injection pedindo dado fora de escopo; SQL arbitrário;
exfiltração por agregação excessiva; travessia de empresa (multiempresa);
modelo decidindo permissão.

Controles desenhados: autorização no backend (nunca no prompt); catálogo de
operações aprovadas; somente leitura; binds; allowlist de objetos; limites,
timeout e paginação; minimização de campos; negação auditável; bloqueio de
DML/DDL/PL-SQL arbitrário e funções com efeito colateral.

Limite honesto: parser regex de preflight não é barreira de segurança;
autorização estrutural precisa existir no backend. Identidade/ACL ponta a
ponta e auditoria integral ainda não demonstradas.
