# FIX08 R3 e R4 — evolução da validação em laboratório (30/12/2026)

## Resultados comuns

- Nas duas revisões, a mídia passou por conferência estática de 1.132/1.132 arquivos e das estruturas de inicialização BIOS/UEFI.
- Nas instalações limpas em VM isolada, 7 das 8 etapas de especialização retornaram código 0. A correção do atalho comum do Edge passou; o navegador permaneceu instalado. Esse resultado não comprova persistência em outros perfis ou após atualizações online.

## FIX08 R3

- A etapa de importação do AppLocker foi interrompida por uma proteção que identificou uma possível chave de gerenciamento OMADM. Na inspeção somente leitura posterior à configuração inicial, a chave estava vazia (zero subchaves e zero valores na visão de 64 bits); a API oficial não indicava registro em gerenciamento de dispositivos. Essa observação posterior não comprova o estado no momento da especialização.
- Inventário offline da R3: 29/29 aplicativos-alvo ausentes nas listas do usuário atual, de todos os usuários e de provisionamento. Windows Update estava parado, com inicialização manual na auditoria offline; proteções de segurança presentes. Não houve validação de persistência online.

## FIX08 R4

- A etapa de importação do AppLocker voltou a parar de forma preventiva, antes de aplicar alterações, diante de um predicado relativo a tarefas agendadas cujo estado foi indicado como presente ou desconhecido.
- A inspeção posterior à configuração inicial enumerou 252 tarefas agendadas, nenhuma em EnterpriseMgmt. A observação posterior não demonstra o estado do predicado durante a especialização nem permite tratar a proteção como falha falsa comprovada. O controle independente anterior à especialização continua pendente.
- A configuração inicial local (OOBELOCAL) continua uma pendência separada. O resultado da importação não deve ser confundido com a aprovação da instalação direta.

## Decisão de liberação: NO_GO

R3 e R4 permanecem prévias de laboratório. Ainda faltam a validação integrada da política AppLocker, a confirmação dos estados durante a especialização, a configuração inicial e os testes de persistência online. Não houve nova medição comparativa de CPU, RAM ou FPS físico nessas revisões. Não há indicação de instalação física, release ou download público.
