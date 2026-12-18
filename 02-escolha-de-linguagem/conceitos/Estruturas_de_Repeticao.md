# Estruturas de Repetição

## Contextualização

Imagine enviar a mesma mensagem para 500 clientes. Escrever esse passo 500 vezes seria inviável, e é aí que entram as **estruturas de repetição**, também chamadas de **laços** ou **loops**: elas executam um mesmo trecho várias vezes de forma automática.

Enquanto as condicionais decidem *qual caminho seguir*, as repetições decidem *quantas vezes executar*. Juntas, formam o **controle de fluxo**, e são indispensáveis para quem atua como Dev Júnior, pois quase todo software percorre listas, valida dados ou processa arquivos.

## Estruturas de Repetição

Um laço executa um bloco de passos **enquanto uma condição for verdadeira** ou **para cada item de um conjunto**. Cada volta é chamada de **iteração**, e ao fim de cada uma o algoritmo decide se continua ou para.

> **No dia a dia:** lavar a louça. _Enquanto_ houver pratos sujos, pegue um, lave e coloque para secar. Quando a pia esvaziar, você para.

Todo laço bem construído tem quatro partes:

|Elemento|Função|Exemplo (encher uma jarra com copos d'água)|
|---|---|---|
|**Inicialização**|Define o ponto de partida|A jarra começa vazia|
|**Condição**|Decide se continua (verdadeiro ou falso)|A jarra já está cheia?|
|**Corpo**|Ação repetida a cada volta|Despejar mais um copo|
|**Atualização**|Muda algo para que a condição mude um dia|O nível da jarra sobe|

### Repetição controlada por condição

Não sabemos quantas voltas serão necessárias: o laço continua enquanto a condição for verdadeira. Há duas variações.

- **Teste no início:** a condição é avaliada antes de cada volta, então o corpo pode **nunca ser executado**.
  > **No dia a dia:** _enquanto_ estiver com fome, coma mais um pedaço. Se já está satisfeito, nem começa.
- **Teste no final:** o corpo é executado **ao menos uma vez**, e só depois a condição é avaliada.
  > **No dia a dia:** provar a comida _e depois_ decidir se precisa de mais sal.

### Repetição controlada por contagem ou coleção

Quando já sabemos o número de voltas ou o conjunto a percorrer:

- **Por contagem:** repete um número definido de vezes. _Ex.: fazer 20 abdominais, contando de 1 a 20._
- **Por coleção:** percorre cada elemento de um conjunto, do primeiro ao último. _Ex.: na chamada, para cada estudante da lista, o professor chama o nome e registra a presença._

|Situação|Estrutura indicada|
|---|---|
|Repetir sem saber quantas vezes, podendo não executar nenhuma|Condição com teste no início|
|Executar ao menos uma vez e depois decidir|Condição com teste no final|
|Repetir um número conhecido de vezes|Contagem|
|Fazer algo com cada item de um conjunto|Coleção|

### Visualizando um laço de repetição

O fluxograma soma os números de 1 a 5 usando teste no início.

```mermaid
flowchart TD
    A([Início]) --> B[Inicialização: contador = 1 e soma = 0]
    B --> C{Contador menor ou igual a 5?}
    C -- Sim --> D[Somar o contador à soma]
    D --> E[Atualização: contador = contador + 1]
    E --> C
    C -- Não --> F[Mostrar a soma]
    F --> G([Fim])
```

A seta da atualização **volta** para a condição, formando um **ciclo**. O laço termina quando a condição se torna falsa, a chamada **condição de parada**.

### Loop infinito

Ocorre quando a condição **nunca se torna falsa**, e o programa fica preso repetindo o mesmo trecho. As causas mais comuns são esquecer a atualização, atualizá-la na direção errada (o contador diminui, mas a condição espera que ele chegue a 10) ou escrever uma condição sempre verdadeira.

> **No dia a dia:** um despertador com a regra "_enquanto_ eu não estiver acordado, toque". Se você nunca acordar, ele toca para sempre.

Antes de rodar um laço, pergunte-se: **o que, dentro do corpo, faz a condição de parada ser alcançada?** Vale lembrar que nem todo laço infinito é erro: servidores e jogos rodam assim de propósito, aguardando eventos até que o programa seja fechado.

### Interrompendo e pulando voltas: break e continue

- **Interrupção antecipada (_break_):** encerra o laço imediatamente, mesmo com a condição ainda verdadeira.
  > **No dia a dia:** procurar as chaves nos bolsos do casaco. Ao encontrá-las, você para de procurar.
- **Salto de iteração (_continue_):** abandona só a volta atual e segue para a próxima, sem encerrar o laço.
  > **No dia a dia:** separar frutas para uma salada. Se uma estiver estragada, descarte-a e passe para a próxima.

O fluxograma busca o primeiro número negativo de uma lista, ignorando os zeros:

```mermaid
flowchart TD
    A([Início]) --> B{Ainda há números na lista?}
    B -- Não --> H[Mostrar: nenhum negativo encontrado]
    B -- Sim --> C[Pegar o próximo número]
    C --> D{O número é zero?}
    D -- Sim, continue --> B
    D -- Não --> E{O número é negativo?}
    E -- Sim, break --> G[Mostrar o número negativo]
    E -- Não --> F[Processar o número]
    F --> B
    G --> I([Fim])
    H --> I
```

O _continue_ devolve o fluxo à pergunta inicial, pulando o resto da volta, enquanto o _break_ desvia o fluxo para fora do ciclo.

## 💻 Veja na Prática

Com o conceito entendido, veja como cada linguagem o coloca em código:

- 🐍 [Estruturas condicionais e de repetição em Python](../../python/01-introducao/03-estruturas-condicionais-e-repeticao.md)
- ☕ [Estruturas condicionais e de repetição em Java](../../java/01-introducao/03-estruturas-condicionais-e-repeticao.md)

## Resumo / Key Takeaways

- A repetição executa um trecho várias vezes e, com as condicionais, forma o **controle de fluxo**.
- Todo laço tem **inicialização**, **condição**, **corpo** e **atualização**.
- **Teste no início** pode não executar o corpo; **teste no final** executa ao menos uma vez.
- Use **contagem** quando o número de voltas é conhecido e **coleção** para percorrer cada item de um conjunto.
- **Loop infinito** é uma condição de parada que nunca é alcançada, geralmente por atualização esquecida ou incorreta.
- **break** encerra o laço; **continue** pula apenas a volta atual.

## Referências

- [CS50's Introduction to Programming with Python, Harvard (Semanas 1 e 2)](https://pll.harvard.edu/course/cs50s-introduction-programming-python)
- [Curso Python: Estruturas de Controle (Gustavo Guanabara)](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6)
- [Curso de Java: Estruturas Condicionais e de Repetição (Gustavo Guanabara)](https://www.youtube.com/watch?v=sTX0UEplF54&list=PLHz_AreHm4dkI2ZdjTwZA4mPMxWTfNSpR)
