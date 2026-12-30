# Metodologia de benchmark / Benchmark methodology

## FIX02 — ensaio histórico de laboratório

Comparação preliminar de Windows original e NDS FIX02 em máquinas virtuais da mesma família de build, cada uma com 2 vCPUs e aproximadamente 6 GiB de RAM. Foram três rodadas de 120 segundos por sistema, sem acesso à internet durante a medição.

- RAM em repouso: **mediana**, em MiB (não média).
- CPU em repouso: **média**, em porcentagem de utilização. Diferenças devem ser expressas em pontos percentuais.
- O arquivo [CSV histórico](../benchmarks/fix02-aggregate.csv) contém somente dois agregados, não as observações brutas, nem resultados individuais de cada rodada.
- Nesta amostra, a redução de RAM foi de 317 MiB; a CPU média não apresentou redução. Sem observações brutas e controle adicional de variabilidade, não é possível estabelecer significância estatística.
- O ensaio é virtual, offline e referente somente à FIX02. Não comprova FPS, desempenho físico, resultados da FIX07 ou desempenho com rede ativa.

Para recalcular a diferença a partir dos agregados, execute da raiz deste repositório, utilizando Python 3 sem dependências extras:

~~~text
python scripts/compare_benchmarks.py
~~~

O script lê o CSV e calcula as diferenças de RAM mediana e CPU média. Não coleta medições, altera configurações ou instala componentes do Windows.

## Auditoria das rodadas FIX02: CPU em repouso

A revisão dos dados do laboratório histórico abrangeu 720 amostras (360 por sistema, três rodadas de 120 segundos). As médias de CPU por rodada foram 2,075%, 0,966667% e 0,941667% no Windows original; 1,875%, 0,941667% e 1,325% na FIX02. A média agregada passou de 1,327778% para 1,380556% (+0,052778 ponto percentual), com mediana de 0% e percentil 95 de 5% em ambos. A variação entre rodadas é muito maior que a diferença agregada. Os convidados usavam a mesma build Pro, 2 vCPUs e aproximadamente 6 GiB de RAM; as rodadas foram feitas em horários distintos, não alternadas, sem captura simultânea da carga e das condições térmicas do host. Portanto, não foi demonstrada significância estatística nem ganho ou perda de CPU.

Na verificação anterior ao teste, o serviço do Windows Update estava parado no original e em execução na NDS. Entre os processos persistentes, a contribuição normalizada de svchost passou de aproximadamente 0,8513 para 0,9527 ponto percentual. São indícios para investigação, não uma causa confirmada: esse subtotal não foi reconciliado com o total de CPU e não há captura ETL, pilhas de execução ou mapa contemporâneo de serviços por PID que permita atribuir o consumo a um serviço específico. No próximo comparativo, serão coletadas medições por processo e serviço com WPR/PerfMon, instrumentação idêntica, condições equivalentes de host e rodadas alternadas; não se antecipa ganho de FPS.

## Próximo protocolo: jogo em hardware físico (planejado)

Notebook de desenvolvimento: Intel Core i3-1115G4, gráficos integrados Intel UHD, 20 GB de RAM.

1. Usar o mesmo notebook, comparar Windows original e NDS em instalações limpas com a mesma família de build, mesma versão do Resident Evil 6, mesmo driver gráfico, mesma resolução, mesmas opções gráficas e mesma ferramenta de medição. Documentar configurações e ordem dos ensaios.
2. Manter alimentação, modo de energia, temperatura ambiente, condições térmicas, rede, perfil de ventoinha e processos externos tão equivalentes quanto possível. Aquecer o jogo e estabilizar a temperatura antes das rodadas; monitorar temperatura e possíveis limites térmicos ou de potência.
3. Executar o mesmo percurso ou benchmark integrado em pelo menos cinco rodadas comparáveis por sistema. Registrar duração, FPS médio, 1% low, tempos por quadro, temperatura, consumo de RAM e utilização de CPU e GPU. Se houver descarte ou repetição de uma rodada, justificar e preservar o resultado original.
4. A pontuação do benchmark de Resident Evil 6 não equivale a FPS. Reportar separadamente a pontuação, se usada, e os FPS medidos por ferramenta compatível. Declarar as limitações da captura.
5. Publicar todas as rodadas, medidas agregadas, condições do teste, variação e limitações, inclusive resultados neutros ou desfavoráveis. Separar dados reais de resultados futuros e não antecipar ganhos.

O teste físico comparativo está pendente. Nenhuma vantagem de FPS está estabelecida.

## English summary

The historical FIX02 test used equivalent VM configurations: 2 vCPUs, approximately 6 GiB RAM, three 120-second offline runs per system. RAM is a median, CPU is a mean, and this repository contains aggregate results only, not raw samples. The calculation script is read-only. Physical testing is planned on the same modest Intel Core i3-1115G4 laptop with integrated Intel UHD graphics and 20 GB RAM, using at least five equivalent Resident Evil 6 runs per system, matching the game, drivers, settings, power and thermal conditions. Frame times, mean FPS and 1% low will be reported separately from the game's benchmark score. No statistical significance or physical FPS gain has been established.
