# NDS Gaming OS

![NDS Gaming OS — desempenho que se prova, prévia em desenvolvimento](assets/nds-banner.svg)

**Otimização que se mede, não que se promete.**

**BETA · SEM RELEASE · SEM DOWNLOAD PÚBLICO**

> Projeto em desenvolvimento · Prévia de laboratório · Sem download público nesta etapa

[Hardware](#hardware-de-desenvolvimento) · [Resultados](#primeiros-resultados) · [Progresso](#progresso-do-projeto) · [Metodologia](docs/benchmark-methodology.md) · [English](#english-overview)

A NDS Gaming OS é uma iniciativa independente para construir instalações personalizadas a partir de mídia oficial do Microsoft Windows 11. Nosso objetivo é reduzir o consumo desnecessário de recursos, preservar a compatibilidade e medir o impacto dos ajustes em jogos, com resultados reproduzíveis.

### Hardware de desenvolvimento

A NDS está sendo desenvolvida em um notebook de potência modesta, equipado com **Intel Core i3-1115G4, gráficos integrados Intel UHD e 20 GB de RAM**. O objetivo é liberar recursos sem comprometer a estabilidade. Os números de RAM abaixo foram obtidos em laboratório virtual; o comparativo físico de FPS no mesmo notebook, entre o Windows original e a NDS, ainda está em preparação.

## FÊNIX FIX09 — reconstrução limpa (01/01/2027)

> **Marco: base oficial validada e laboratório reconstruído.** O FIX09 é uma nova etapa de desenvolvimento, não uma versão lançada.

| Verificação | Resultado |
| --- | --- |
| Mídia Microsoft Windows 11 26H2, build 26300.9457, x64, pt-BR | SHA-256 correspondente ao publicado pela Microsoft |
| Inventário DISM | 6 edições identificadas; Professional no índice 4 |
| Ambiente de teste | VirtualBox 7.2.24 e Windows ADK 10.1.26100.9457 |
| Boot de controle | Tela inicial do instalador oficial alcançada em português, UEFI, Secure Boot e TPM 2.0 |
| Testes automatizados de código | **125/125 aprovados** (manifesto, digest, caminhos e cenários negativos; não são testes de instalação) |
| Revisão técnica | Seis revisões independentes de compatibilidade, segurança, código, ferramentas e metodologia |
| FPS físico / desempenho do FIX09 | **Ainda não medido** |

A reconstrução utiliza mídia [oficial da Microsoft](https://www.microsoft.com/pt-br/software-download/windows11), preservada sem alterações. A comparação A/B será feita em VMs equivalentes de 2 vCPUs e 6 GiB, uma por vez. Instalação, integridade, recuperação, segurança, atualizações e compatibilidade serão verificadas antes de qualquer alegação de ganho.

**Próximo marco:** inventário offline, candidata com mudanças incrementais e repetição dos testes de instalação e persistência. FIX08 permanece como referência histórica; seus resultados não validam o FIX09.

**Estado de publicação: NO_GO para instalação física ou distribuição da ISO.** Somente evidências verificáveis do progresso.

English: Official Windows 11 26H2 media, Professional x64 pt-BR metadata and isolated UEFI/Secure Boot/TPM 2.0 boot validated; 125 code tests passed. Candidate installation and performance measurements are pending.

## Primeiros resultados

### FIX02 — comparação preliminar em máquina virtual

![Gráfico FIX02: economia mediana de 317 MiB de RAM em VM, 12,17%; CPU sem ganho comprovado e FPS físico pendente](assets/fix02-preliminary-results.svg)

| Métrica | Windows original | NDS FIX02 | Resultado |
| --- | ---: | ---: | --- |
| RAM mediana em repouso | 2.604 MiB | 2.287 MiB | **−317 MiB (−12,17%)** |
| CPU média em repouso | 1,33% | 1,38% | Sem redução comprovada |
| FPS em hardware físico | — | — | Teste pendente |

Laboratório: mesma família de build, 2 vCPUs, aproximadamente 6 GiB de RAM, três rodadas de 120 segundos por sistema, sem internet durante a medição. Os resultados são preliminares e não representam ganho de FPS, nem desempenho de uma versão posterior. Atividades em segundo plano podem afetar diferenças pequenas de CPU. O CSV publicado contém somente os agregados, não as medições brutas; não estabelecemos significância estatística.

**Confira o cálculo:** [dados agregados (CSV)](benchmarks/fix02-aggregate.csv) · [script de comparação somente leitura (Python)](scripts/compare_benchmarks.py) · [metodologia completa](docs/benchmark-methodology.md).

### Evolução do laboratório

- **FIX06:** integridade DISM e SFC verificada, 27/27 aplicativos-alvo ausentes offline; 24/27 permaneceram ausentes após uma janela limitada de rede e reinicialização.
- **FIX07:** primeira entrada automática no desktop em teste isolado; importação de 157 associações, preservando 153 e configurando quatro para o Brave. Os demais critérios de instalação, privacidade e desempenho continuam em validação.
- **Edge:** mantido por decisão do projeto; a execução em segundo plano foi observada inativa no teste offline. Isso não equivale à remoção do navegador nem comprova comportamento permanente com rede ativa.

**FIX07 — atualização de laboratório em 30/12/2026:**

- Inventário offline: 29/29 aplicativos-alvo ausentes. Após janela de rede NAT de 859 segundos (14min19s), incluindo reinicialização, 27/29 permaneceram ausentes. DevHome e CrossDevice retornaram registrados e provisionados; GameAssist não retornou nesta janela. Isso não comprova remoção permanente.
- Integridade: DISM ScanHealth e SFC concluídos com código de saída 0. A inicialização real do WinRE e o retorno ao Windows foram aprovados na VM.
- As quatro associações do Brave persistiram após reiniciar. Nenhum novo processo msedge.exe foi observado nos intervalos monitorados, com lacuna durante a reinicialização; o Edge e o WebView2 foram preservados. Não se comprova ausência permanente de processos.
- Cursor personalizado e comportamento de atualização de drivers seguem pendentes: a atualização automática de driver reapareceu no teste.
- **Teste controlado A/B de drivers (FIX07, somente VM):** antes da conexão à rede, o teste B recebeu a política de busca automática de drivers `SearchOrderConfig=0`. Ambos seguiram janela NAT de 859 segundos (14min19s), com reinicialização após 7min51s. No teste A, foram registrados 18 drivers, incluindo Voice Clarity instalado automaticamente; no B, 17 drivers e `VoiceClarityBound=0` ao final offline. Ambos mantiveram 27/29 aplicativos-alvo ausentes; DevHome e CrossDevice retornaram e GameAssist não retornou na janela observada. Resultado limitado a este ensaio, sem comprovação de bloqueio permanente ou de funcionamento dos drivers no hardware físico.
- **Piloto de experiência visual (FIX07, ramo isolado em VM, ainda não integrado à ISO):** em um novo perfil local padrão, a primeira entrada e uma reinicialização normal mantiveram o papel de parede FenixWide, tema vermelho, cursor ciano nativo e as quatro associações BraveHTML (http, https, .htm, .html). O menu Iniciar manteve Explorador de Arquivos e Configurações; a barra exibiu Iniciar e Explorador, sem Edge fixado nesse perfil. O atalho comum do Edge foi removido com backup, sem alteração nos outros 28 atalhos nem nos 1.404 arquivos do Edge (resumos de integridade idênticos). O binário do Edge foi preservado, com zero processos na leitura offline. A recomendação Introdução ainda estava visível. O piloto não demonstra permanência em outras superfícies ou após atualização online; integração e teste de instalação limpa da ISO seguem pendentes.
- **Piloto AppLocker em modo somente auditoria (FIX07, VM isolada):** após uma janela de rede de 859,031 segundos e reinicialização aos 472,45 segundos, foram registrados 16 eventos de auditoria do tipo 8024 de implantação (8 DevHome e 8 CrossDevice), todos no contexto SYSTEM; nenhum evento inesperado nem do tipo 8025. A política efetiva permaneceu AuditOnly após reiniciar, sem alteração da inicialização dos serviços. Os dois aplicativos foram instalados, como esperado em auditoria: o resultado demonstra detecção, não bloqueio real ou remoção permanente. A VM foi mantida offline após o teste. As proteções de segurança foram preservadas; não houve aplicação de bloqueio obrigatório. O piloto seguinte foi aprovado e executado separadamente, conforme resultado abaixo.
- **Piloto AppLocker com bloqueio Appx habilitado (FIX07, VM isolada):** em uma janela NAT de 859,026 segundos, com reinicialização aos 472,5 segundos, ocorreram dois eventos de implantação do tipo 8025 (um DevHome e um CrossDevice, contexto SYSTEM), zero do tipo 8024 e nenhum bloqueio inesperado de implantação ou de outra categoria. No inventário final, ambos os alvos tinham zero registros, provisionamentos, pacotes em preparação, diretórios WindowsApps ou chaves AppxAllUserStore correspondentes. Dos quatro resultados de Windows Update, os dois alvos falharam como esperado, enquanto a inteligência de segurança do Defender e um driver de áudio não relacionado foram atualizados com sucesso (18 drivers ao final; ensaio distinto do anterior com 17). Defender, proteção contra adulteração e os três perfis de firewall permaneceram ativos; as quatro associações do Brave persistiram, e a amostra offline mostrou zero processos Edge. Não houve mudança nos tipos de inicialização dos serviços. O bloqueio foi comprovado apenas nessa janela e VM isolada: não há garantia indefinida, integração à ISO, teste de instalação limpa ou resultado de FPS físico.
- **Diagnóstico em repouso (FIX07, ramo isolado em VM):** medição offline com 2 vCPUs e 6.144 MiB de RAM, após 30 minutos de estabilização; 360 amostras em três rodadas de 120 segundos. CPU média de 1,2222%, mediana de 0% e P95 de 5%; RAM usada média de 2.036,3067 MiB (aprox. 1,99 GiB) e RAM disponível média de 4.088,5722 MiB. O serviço Windows Update estava parado nas amostras de todas as rodadas, sem consultas WUA durante o diagnóstico. O grupo svchost foi o principal grupo persistente observado, sem atribuição causal a um serviço específico. Trata-se de diagnóstico isolado, não de uma versão integrada à ISO; as condições diferem do teste histórico FIX02, que reportou RAM mediana, e não permitem comparação direta. A atividade do host e a instrumentação podem influenciar os resultados. Não há comprovação de ganho de CPU ou FPS.
- **Decisão de liberação: NO_GO**. A FIX07 permanece em laboratório, sem indicação de instalação física ou download público.

Os resultados não significam que a imagem esteja pronta para uso físico. Alguns aplicativos ainda podem retornar após conectar à internet. A recuperação e os drivers do hardware real também exigem testes.

## Progresso do projeto

- [x] Primeiro comparativo histórico de RAM e CPU em VM (FIX02).
- [x] Verificações DISM e SFC no laboratório FIX06.
- [x] Primeira entrada automática no desktop na FIX07 e validação das associações.
- [x] FIX07: DISM ScanHealth, SFC e inicialização/retorno do WinRE verificados em VM.
- [x] FIX07: quatro associações do Brave persistiram após reinicialização; inventário offline e teste limitado com rede concluídos.
- [ ] Corrigir o retorno de DevHome e CrossDevice na FIX07 e repetir os testes com rede por período mais amplo; GameAssist não retornou na janela avaliada.
- [ ] Integrar a correção visual à ISO e validar tema, cursor, menu e barra em uma nova instalação limpa.
- [x] Piloto isolado em VM: FenixWide, tema vermelho, cursor ciano e associações do Brave persistiram na primeira entrada e após um reinício; Edge preservado e não fixado no perfil testado.
- [ ] Ampliar a validação online dos processos em segundo plano, mantendo Edge e WebView2; cobrir a lacuna durante reinicialização.
- [ ] Corrigir o reaparecimento de atualização automática de driver; validar drivers de áudio, Wi-Fi e gráficos integrados em hardware físico, manutenção e recuperação.
- [ ] Comparar FPS e tempos de quadro em hardware físico no mesmo notebook.
- [ ] Revisar o construtor e preparar uma versão estável para publicação, sem redistribuir o Windows.

## Próximos passos

1. Validar instalação, compatibilidade, manutenção, recuperação e comportamento após reiniciar.
2. Comparar desempenho em repouso em condições idênticas.
3. Medir FPS médio, 1% low e tempos de quadro no Resident Evil 6 no mesmo notebook, primeiro no Windows original e depois na NDS, com a mesma versão do jogo, driver, resolução, alimentação e configurações.
4. Disponibilizar código próprio, instruções de construção, metodologia e resultados anonimizados quando estiverem prontos para revisão pública.

**O objetivo é demonstrar resultados que outras pessoas possam reproduzir, não declarar um campeão sem comparação justa.**

## Distribuição e licenças

Este repositório apresenta o projeto, sua metodologia, dados agregados e um pequeno script de cálculo somente leitura. Não contém uma distribuição do Windows, mídia modificada, chaves de ativação, instaladores proprietários nem código de terceiros. A futura ferramenta deve ser usada com mídia [oficial do Windows 11](https://www.microsoft.com/pt-br/software-download/windows11) e licença válida. A publicação do construtor será precedida por revisão de direitos, licenças e dados privados.

Projeto independente, não afiliado, patrocinado ou aprovado pela Microsoft. Microsoft e Windows são marcas do grupo Microsoft.

---

## English overview

**Windows optimization should be measured, not promised.**

NDS Gaming OS is an independent Windows 11 customization-builder project currently under laboratory development. A preliminary FIX02 virtual-machine comparison showed 317 MiB (12.17%) lower median idle memory; average idle CPU did not improve. Physical gaming FPS has not yet been established. The project will publish reproducible methodology, original builder code, known limitations, and verified results when ready. No modified Windows image is distributed.

Development is taking place on a modest Intel Core i3-1115G4 laptop with integrated Intel UHD graphics and 20 GB of RAM. Physical FPS measurements on that same laptop are planned, not yet established.

The project keeps Microsoft Edge installed, while aiming to prevent unnecessary background execution. The offline observation of inactive background processes does not yet establish online persistence. See the [benchmark methodology](docs/benchmark-methodology.md), [aggregate data](benchmarks/fix02-aggregate.csv) and [read-only calculation script](scripts/compare_benchmarks.py).

Development preview — not a production release.
