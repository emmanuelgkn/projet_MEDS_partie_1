## Orga des nouveaux fichiers

Merci de mettre les nouveaux fichiers sur vos dépôts locaux aux paths suivant : 

meds_language.py > ./src/tau2/.

llm_agent.py > ./src/tau2/agents/.

user_simulator.py > ./src/tau2/user/.

evaluate_nl_assertion.py > ./src/tau2/evaluator/.

evaluator_communicate.py > ./src/tau2/evaluator/.



## Changement de Prompt


* User : UserSimulator > ./src/tau2/user/user_simulator.py 
Ajouter le prompt : you will answer in  <INSERT_LANGUAGE> dans les différents SYSTEM_PROMPT


* Agent : LLMAgent > ./src/tau2/agent/llm_agent.py 
Ajouter le prompt : you will answer in <INSERT_LANGUAGE>
dans les différents SYSTEM_PROMPT


* evaluator NLP : evaluate_nl_assertion > ./src/tau2/evaluator/evaluator_nl_assertions 
Ajouter le prompt : you will translate the nl_assertion in <INSERT_LANGUAGE>
dans le SYSTEM_PROMPT



## Hyperparamètres de l'expérience

Pour checker ses crédits et ses clés : https://litellm.isir.upmc.fr/ui/login/?redirect_to=https%3A%2F%2Flitellm.isir.upmc.fr%2Fui%2F puis virtual keys puis keys  

<trial_count> : nb de passe = 3

<task_count> : nombre de tache = 10

modèles testés : 

https://models.litellm.ai/?q=gpt-nano



|Nom du modèle | Provider (à mettre dans <llm_name>) |Prix (par M de token)|
| :--- | :---: | ---: |
|gpt-oss-20B | bedrock_mantle/sa-east-1/openai.gpt-oss-safeguard-20b | 0.24 dollars|
|gpt-4.1-nano | azure/gpt-4.1-nano | 0.40 dollars
|gpt-5-nano | azure/gpt-5-nano | 0.40 dollars | 
|gpt-3.5-turbo | gpt-3.5-turbo | 1.50 dollars |

##  Points pratiques 


* Lancer une évaluations :

```bash
	TAU2_CONV_LANGUAGE=<langue> (fr pour français, en pour anglais) 
	uv run tau2 run --domain <domain> 
	--agent-llm <llm_name> 
	--agent-llm-args <arguments to pass to the agents> (ex : {"temperature" : 0.5})
	--user-llm <llm_name>
	--user-llm-args <arguments to pass to the user>
	--num-trials <trial_count> (3 ducoup)
	--num-tasks <task_count>
	--task-ids <specific id of the task> (regarder dans tau2/data/tau2/domains/nom_du_domaine_choisi/tasks.json)
```

génère des résultats sur /data/simulations.

* Pour checker les résultats :

```bash
uv run tau2 view --dir <dossier contenant les fichiers simulations> (dans tau2/data/simulations) 
		--file <chemin du résultat spécifique à analyser (au format json) > 
		--only-show-failed (voir uniquement les tâches qui ont échoué) 
		--only-show-all-failed (voir les tâches qui ont échoué dans tous les essais).
```


##  Mettre les resultats 

[Rapport](https://letx.app/editor/445aa1c6-b17a-4973-bcb9-f11a75083fa6?docId=d2ff8985-c3ef-4591-9412-df59fdcabef2)

Une sous partie par domaine à partir de la partie 3 : vos expériences que vous avez mené (adaptations du protocole expérimental, les tasks choisis et les critères qui vous ont conduit à ce choix, si vous utiliser des modes style oracle, etc)

Une sous partie par domaine à partir de la partie 4 : les résultats des expériences menées (merci de mettre sous la forme de tableau avec les pass^k, les task_id, analyse éventuelles)







	
	
	
	



