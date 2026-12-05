# Tests du domaine airline

## Tests en anglais

### Essai 1

```bash
tau2 run --domain airline --agent-llm openai/gpt-5.4-nano --user-llm openai/gpt-5.4-nano --num-trials 3 --num-tasks 1
```

Aucune tâche n'a été réussie ça ne marche pas du tout le modèle `gpt-5.4-nano` est trop petit pour être utilisé pour les tests.  
On à un reward  $pass^k=0$ avec $k=1,2,3$.

### Essai 2

```bash
tau2 run --domain airline --agent-llm openai/gpt-5.4-mini --user-llm openai/gpt-5.4-mini --num-trials 3 --num-tasks 1
```

Ici le mini s'en sort un peu mieux avec un $pass^1=0.333$ et $0$ pour les autres valeurs de $k$ c'est donc encore trop faible pour moi.  
Sachant que jusqu'ici je n'ai utilisé qu'a peine $1\%$ de mes crédits je pense qu'on peut aller sur des modèles un peu plus gros.

### Essai 3

```bash
tau2 run --domain airline --agent-llm openai/gpt-5.4 --user-llm openai/gpt-5.4 --num-trials 3 --num-tasks 1
```

Le modèle `gpt-5.4` à parfaitement maché sur cet essai avec $pass^3=1$ donc on va peut être rester la dessus pour effectuer nos tests.  
Concernant le coût l'appel pour 3 essais sur 1 tâche m'a coûté exactement $\$0.02$ donc si on fait $\times 10$ on obtient pour un essai complet un coût total de $\$0.2$ ce que je trouve correct pour ma part.
