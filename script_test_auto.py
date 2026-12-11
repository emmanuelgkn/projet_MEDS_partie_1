
import os
import subprocess

# Languages to evaluate
LANGUAGES = ["en", "fr"]

# Benchmark configuration
DOMAIN = "telecom"# A changer selon vos domaines respectifs 


AGENT_MODEL = "gpt-5-nano" #A changer si on se met d'accord sur un modèle
USER_MODEL = "gpt-5-nano"  # de même
NUM_TRIALS = 3

SEED=5 #Changer pour la reproductivité
MAX_STEPS=200



TASK_IDS = [           #mettre les task_id_voulues
    "[task_id_1]", 
    "[task_id_2]",
    "[task_id_3]",
    "[task_id_4]",
    "[task_id_5]",
    "[task_id_6]",
    "[task_id_7]",
    "[task_id_8]",
    "[task_id_9]",
    "[task_id_10]"
]


for language in LANGUAGES:

    print(f"\n{'=' * 50}")
    print(f"Running TAU-2 with language: {language}")
    print(f"{'=' * 50}\n")

    # Copy current environment
    env = os.environ.copy()

    # Freeze dependencies and select conversation language
    env["UV_FROZEN"] = "1"
    env["TAU2_CONV_LANGUAGE"] = language

    # Unique output directory for each language
    save_name = f"{DOMAIN}_{AGENT_MODEL}_{language}" #Resultats dans ./data/simulations/save_name/results.json

    cmd = [
        "uv", "run", "tau2", "run",
        "--domain", DOMAIN,
        "--agent-llm", AGENT_MODEL,
        "--user-llm", USER_MODEL,
        "--num-trials", str(NUM_TRIALS),
        "--task-ids", 
        *TASK_IDS,
        "--max-steps", str(MAX_STEPS),
        "--save-to", save_name,
        "--seed", str(SEED)
    ]

    subprocess.run(
        cmd,
        check=True,
        env=env,
    )

print("\nAll language experiments completed.")

