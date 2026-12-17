# 04. git stash — Guardando Alterações Temporariamente

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Histórico e Ajustes](./README.md)

## 🎯 O que faz

O `git stash` guarda temporariamente as alterações que você ainda não commitou (tanto do diretório de trabalho quanto da *staging area*) em uma pilha local e deixa o seu diretório limpo. Assim, você pode trocar de branch ou corrigir um bug urgente sem precisar criar um commit inacabado.

> 💡 **Analogia — Guardando o Quebra-Cabeça da Mesa:**
> Imagine que você está montando um quebra-cabeça na mesa da sala e precisa liberar espaço rapidamente para fazer outra tarefa urgente. Em vez de desmontar tudo o que já montou, você desliza o quebra-cabeça inteiro para uma **gaveta segura** para retomar exatamente de onde parou depois.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git stash` | Guarda as alterações de arquivos rastreados na pilha. | Para limpar a mesa rapidamente sem criar commit. |
| `git stash push -m "mensagem"` | Guarda as alterações com uma descrição legível. | **Recomendado no dia a dia**, para não esquecer o que guardou em cada stash. |
| `git stash -u` (ou `--include-untracked`) | Inclui também arquivos novos ainda não rastreados pelo Git. | Quando você criou arquivos novos além de editar os existentes. |
| `git stash list` | Lista todos os stashes guardados e seus índices (`stash@{0}`, `stash@{1}`...). | Para conferir o que está guardado na pilha. |
| `git stash show -p` | Mostra o diff detalhado (linha a linha) do stash mais recente (ou de `stash@{n}`). | Para revisar o conteúdo de um stash antes de aplicá-lo ou apagá-lo. |
| `git stash apply` | Reaplica o stash **sem removê-lo** da pilha. | Quando você pode precisar aplicar o mesmo stash em outra branch também. |
| `git stash pop` | Reaplica o stash e o **remove** da pilha se não houver conflitos. | No fluxo normal de retomar o trabalho onde parou. |
| `git stash branch <nome>` | Cria uma nova branch a partir do commit original do stash e aplica as alterações nela. | Quando a branch atual mudou muito e aplicar o stash direto causaria conflitos. |
| `git stash drop stash@{n}` | Remove um registro específico da pilha. | Para descartar um stash que não serve mais. |
| `git stash clear` | Apaga **todos** os registros da pilha de uma vez. | Para faxinar completamente a pilha (use com cautela). |

---

## 💻 Exemplos Práticos e Saída Esperada

### 1. Guardar alterações com uma mensagem descritiva (`push -m`)

```bash
git stash push -m "WIP: ajusta validacao do formulario"
```

```console
Saved working directory and index state On feature/cadastro: WIP: ajusta validacao do formulario
```

Se também criou arquivos novos ainda não rastreados, adicione `-u`:

```bash
git stash push -u -m "WIP: cria componente de alerta"
```

### 2. Listar e inspecionar o que está guardado (`list` e `show -p`)

```bash
git stash list
```

```console
stash@{0}: On feature/cadastro: WIP: cria componente de alerta
stash@{1}: On feature/cadastro: WIP: ajusta validacao do formulario
stash@{2}: WIP on main: e4f5a6b Cria tela inicial
```

Para ver exatamente quais linhas foram guardadas em um stash específico:

```bash
git stash show -p stash@{1}
```

```console
diff --git a/src/validacao.js b/src/validacao.js
index 3b4c5d6..7e8f9a0 100644
--- a/src/validacao.js
+++ b/src/validacao.js
@@ -4,3 +4,4 @@ export function validarEmail(email) {
   return email.includes("@");
 }
+// TODO: validar dominio
```

### 3. Recuperar alterações (`apply` vs. `pop`)

```bash
# Recupera e mantém na pilha
git stash apply stash@{1}

# Recupera o mais recente e remove da pilha (se não houver conflito)
git stash pop
```

### 4. Transformar um stash em uma nova branch (`stash branch`)

Se a sua branch avançou bastante e você quer aplicar o stash sem dor de cabeça:

```bash
git stash branch feature/resgate-validacao stash@{1}
```

```console
Switched to a new branch 'feature/resgate-validacao'
On branch feature/resgate-validacao
Changes not staged for commit:
  modified:   src/validacao.js
Dropped stash@{1} (a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0)
```

### 5. Remover registros antigos (`drop` e `clear`)

```bash
# Remove apenas um registro específico
git stash drop stash@{0}

# Remove todos os registros guardados
git stash clear
```

### 6. Lidando com conflitos ao recuperar um stash

Se os mesmos trechos de código mudaram na branch desde que você guardou o stash, o `apply`/`pop` pausará com conflito:

```bash
# 1. Veja os arquivos em conflito
git status

# 2. Resolva os marcadores de conflito no editor e salve
# 3. Confira o estado final
git status
```

Note que, se ocorrer conflito durante um `git stash pop`, o Git **não apaga o stash automaticamente** da pilha — ele o preserva por segurança até você confirmar tudo e rodar `git stash drop` se desejar.

---

## 🗺️ Diagrama Visual

```mermaid
flowchart TD
    WIP["Alterações em andamento no Working Tree"]
    STASH["git stash push -m 'mensagem'"]
    CLEAN["Diretório de trabalho limpo"]
    URGENT["Trocar de branch / resolver urgência"]
    POP["git stash pop (ou git stash branch)"]
    RESUME["Retomar trabalho de onde parou"]

    WIP --> STASH --> CLEAN --> URGENT --> POP --> RESUME
```

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Sempre nomeie seus stashes com `git stash push -m "..."`.**
> Sem mensagem, a lista fica cheia de entradas genéricas `WIP on main: ...` e em poucos dias você não saberá mais o que existe em cada uma.

> [!WARNING]
> **O stash é estritamente local e temporário:** ele **não** é enviado no `git push` e pode se perder facilmente com um `git stash clear` acidental. Não use o stash como "lixeira" ou armazenamento de longo prazo — se o trabalho merece ficar salvo por dias, crie uma branch temporária e faça um commit.

> [!NOTE]
> Por padrão, arquivos novos ainda não adicionados com `git add` (*untracked*) ficam de fora do `git stash`. Lembre-se da flag `-u` quando criar arquivos novos.

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-stash`](https://git-scm.com/docs/git-stash)
- [Pro Git — Stashing e Limpeza](https://git-scm.com/book/pt-br/v2/Ferramentas-do-Git-Stashing-e-Limpeza)
- [Guia: Pausando e resgatando trabalho com Stash](../../guias/guia-06-pausando-e-resgatando-trabalho-com-stash.md)
- [Comando relacionado: `git switch`](../ramificacao/02-git-switch-e-checkout.md)

---

[⬅️ Anterior: git revert](./03-git-revert.md) | [📚 Índice da Categoria](./README.md) | [Próximo: git rebase ➡️](./05-git-rebase.md)
