# NDS Gaming OS

**Windows otimizado tem que provar, não prometer.**

> Projeto em desenvolvimento · Prévia de laboratório · Sem download público nesta etapa

A NDS Gaming OS é uma iniciativa independente para construir instalações personalizadas a partir de mídia oficial do Microsoft Windows 11. Nosso objetivo é reduzir o consumo desnecessário de recursos, preservar a compatibilidade e medir o impacto dos ajustes em jogos, com resultados reproduzíveis.

### Hardware de desenvolvimento

A NDS está sendo desenvolvida em um notebook de potência modesta, equipado com **Intel Core i3-1115G4, gráficos integrados Intel UHD e 20 GB de RAM**. O objetivo é liberar recursos sem comprometer a estabilidade. Os números de RAM abaixo foram obtidos em laboratório virtual; o comparativo físico de FPS no mesmo notebook, entre o Windows original e a NDS, ainda está em preparação.

## Primeiros resultados

### FIX02 — comparação preliminar em máquina virtual

| Métrica | Windows original | NDS FIX02 | Resultado |
| --- | ---: | ---: | --- |
| RAM mediana em repouso | 2.604 MiB | 2.287 MiB | **−317 MiB (−12,17%)** |
| CPU média em repouso | 1,33% | 1,38% | Sem redução comprovada |
| FPS em hardware físico | — | — | Teste pendente |

Laboratório: mesma família de build, 2 vCPUs, aproximadamente 6 GiB de RAM, três rodadas de 120 segundos por sistema, sem internet durante a medição. Os resultados são preliminares e não representam ganho de FPS, nem desempenho de uma versão posterior. Atividades em segundo plano podem afetar diferenças pequenas de CPU.

### Evolução do laboratório

- **FIX06:** integridade DISM e SFC verificada, 27/27 aplicativos-alvo ausentes offline; 24/27 permaneceram ausentes após uma janela limitada de rede e reinicialização.
- **FIX07:** primeira entrada automática no desktop em teste isolado; importação de 157 associações, preservando 153 e configurando quatro para o Brave. Os demais critérios de instalação, privacidade e desempenho continuam em validação.

Os resultados não significam que a imagem esteja pronta para uso físico. Alguns aplicativos ainda podem retornar após conectar à internet. A recuperação e os drivers do hardware real também exigem testes.

## Próximos passos

1. Validar instalação, compatibilidade, manutenção, recuperação e comportamento após reiniciar.
2. Comparar desempenho em repouso em condições idênticas.
3. Medir FPS médio, 1% low e tempos de quadro no Resident Evil 6 no mesmo notebook, primeiro no Windows original e depois na NDS, com a mesma versão do jogo, driver, resolução, alimentação e configurações.
4. Disponibilizar código próprio, instruções de construção, metodologia e resultados anonimizados quando estiverem prontos para revisão pública.

**O objetivo é demonstrar resultados que outras pessoas possam reproduzir, não declarar um campeão sem comparação justa.**

## Distribuição e licenças

Esta página é somente uma apresentação do projeto; não contém uma distribuição do Windows, mídia modificada, chaves de ativação, instaladores proprietários nem código de terceiros. A futura ferramenta deve ser usada com mídia [oficial do Windows 11](https://www.microsoft.com/pt-br/software-download/windows11) e licença válida. A publicação de código será precedida por revisão de direitos, licenças e dados privados.

Projeto independente, não afiliado, patrocinado ou aprovado pela Microsoft. Microsoft e Windows são marcas do grupo Microsoft.

---

## English overview

**Windows optimization should be measured, not promised.**

NDS Gaming OS is an independent Windows 11 customization-builder project currently under laboratory development. A preliminary FIX02 virtual-machine comparison showed 317 MiB (12.17%) lower median idle memory; average idle CPU did not improve. Physical gaming FPS has not yet been established. The project will publish reproducible methodology, original builder code, known limitations, and verified results when ready. No modified Windows image is distributed.

Development is taking place on a modest Intel Core i3-1115G4 laptop with integrated Intel UHD graphics and 20 GB of RAM. Physical FPS measurements on that same laptop are planned, not yet established.

Development preview — not a production release.
