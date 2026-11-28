###----------------Changement de Prompt ----------------------- ##

User : UserSimulator > ./src/tau2/user/user_simulator.py 
Ajouter le prompt : you will answer in  <INSERT_LANGUAGE> dans les différents SYSTEM_MESSAGE


Agent : LLMAgent > ./src/tau2/agent/llm_agent.py 
Ajouter le prompt : you will answer in <INSERT_LANGUAGE>
dans les différents SYSTEM_MESSAGE


evaluator NLP : evaluate_nl_assertion > ./src/tau2/evaluator/evaluator_nl_assertions 
Ajouter le prompt : you will translate the nl_assertion in <INSERT_LANGUAGE>
dans le SYSTEM_MESSAGE

evaluation Communicate : evaluate_communicate_info > ./src/tau2/evaluator/evaluator_communicate
Ajouter le prompte : COMMUNICATE_JUDGE_LANGUAGE_ADDENDUM_TEMPLATE = """ LANGUAGE
- The customer speaks the language with ISO 639-1 code '{language}'. The agent may have conveyed the information in that language, in English, in a romanized/transliterated form, or in a mix; all of these are valid. """


###-------------- Hyperparamètres de l'expérience ------------###

k : nb de passe = 3

modèle testé : 

https://models.litellm.ai/?q=gpt-nano

gpt-oss-20B : bedrock_mantle/sa-east-1/openai.gpt-oss-safeguard-20b -> 0.24 dollars/1M token

gpt-4.1-nano : azure/gpt-4.1-nano -> 0.40 dollars/1M token

gpt-5-nano : azure/gpt-5-nano -> 0.40 dollars/1M token 

gpt-3.5-turbo -> 1.50 dollars/1M token 

###------------ Points pratiques ------------------------- ###


Lancer une évaluations :

uv run --domain <domain> 
	--agent-llm <llm_name> 
	--agent-llm-args <arguments to pass to the agents> (ex : {"temperature" : 0.5})
	--user-llm <llm_name>
	--agent-llm-args <arguments to pass to the user>
	--num-trials <trial_count> (3 ducoup)
	--num-tasks <task_count>
	--task-ids <specific id of the task> (regarder dans tau2/data/tau2/domains/nom_du_domaine_choisi/tasks.json)
	
génère des résultats sur /data/simulations.
Pour checker les résultats :

uv run tau2 view --dir <dossier contenant les fichiers simulations> (dans tau2/data/simulations) --file <chemin du résultat spécifique à analyser (au format json) > --only-show-failed (voir uniquement les tâches qui ont échoué) --only-show-all-failed (voir les tâches qui ont échoué dans tous les essais).









	
	
	
	



