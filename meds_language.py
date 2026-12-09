"""Langue des échanges agent/utilisateur (projet MEDS, M2 MIND).

Ajout local, hors benchmark officiel. Rétroportage minimal, sur la version
tau2-bench du groupe (b7ea9074), du mécanisme multilingue de tau2-bench 2.0
(``src/tau2/multilingual/runtime.py``, ``agent_guidance.py`` et
``src/tau2/user/guidelines.py`` de la v2) :

    TAU2_CONV_LANGUAGE   non définie ou vide -> comportement original, octet pour octet
                         code de LANGUAGES   -> conversation dans cette langue

Ce qui est repris de la v2 (textes recopiés, adaptés là où c'est indiqué) :
- Agent : consigne de langue + règle sur les arguments d'outils, ajoutées à la
  fin de la politique (v2 : ``agent_domain_policy`` / ``agent_language_guidance``),
  et phrase de transfert vers un humain traduite (v2 : ``localized_transfer_policy``).
- Utilisateur : directive de langue avant « ## Core Principles » et rappel final
  après le scénario (v2 : ``_DIRECTIVE`` / ``_REMINDER``, mode texte).
- Accueil de l'agent traduit (v2 : ``agent_greeting`` des packs).

Ce qui n'est volontairement PAS repris :
- Personas régionales (registre, dialecte, code-switching) et base de données
  localisée : elles changeraient autre chose que la langue.
- Évaluateur (juge COMMUNICATE « sémantique » de la v2) : inchangé ici, toute
  modification de l'évaluation est une décision du groupe, mesurée à part.

Différence voulue avec la v2 : les consignes s'appliquent aussi en anglais
quand la variable vaut "en". Les conditions ne diffèrent alors que par le nom
de la langue (et son écriture), ce qui isole l'effet de la langue de l'effet
« ajout d'une consigne ».
"""

from __future__ import annotations

import os
from typing import NamedTuple, Optional

ENV_VAR = "TAU2_CONV_LANGUAGE"


class Language(NamedTuple):
    name: str  # nom anglais, inséré dans les consignes
    script: str  # écriture attendue (v2 : agent_language_clause)
    greeting: str  # premier message de l'agent (v2 : agent_greeting)
    transfer_line: Optional[str]  # v2 : _TRANSFER_LINES ; None -> consigne générique


# Pour ajouter une langue : une entrée. es, pt, hi, zh, ko : textes des packs v2.
LANGUAGES: dict[str, Language] = {
    "en": Language("English", "Latin script", "Hi! How can I help you today?", None),
    "fr": Language(
        "French",
        "Latin script",
        "Bonjour ! Comment puis-je vous aider aujourd'hui ?",
        "Je vous transfère à un conseiller. Veuillez patienter.",
    ),
    "es": Language(
        "Spanish",
        "Latin script",
        "¡Hola! ¿En qué puedo ayudarle?",
        "Le voy a comunicar con un agente. Por favor, permanezca en la línea.",
    ),
    "pt": Language(
        "Portuguese",
        "Latin script",
        "Olá! Como posso ajudar?",
        "Vou transferir você para um atendente. Por favor, aguarde.",
    ),
    "hi": Language(
        "Hindi",
        "Devanagari script",
        "नमस्ते! बताइए, मैं आपकी कैसे मदद करूँ?",
        "आपको एक प्रतिनिधि से जोड़ा जा रहा है। कृपया प्रतीक्षा करें।",
    ),
    "zh": Language(
        "Mandarin",
        "Simplified Chinese characters",
        "您好！请问有什么可以帮您？",
        "现在为您转接人工客服，请稍候。",
    ),
    "ko": Language(
        "Korean",
        "Hangul",
        "안녕하세요, 무엇을 도와드릴까요?",
        "상담원에게 연결해 드리겠습니다. 잠시만 기다려 주세요.",
    ),
}

# --- Agent (v2 : agent_language_clause du pack + agent_language_guidance) ---
AGENT_LANGUAGE_GUIDANCE = (
    "Respond in {language} using {script}; keep all tool calls, arguments, and "
    "structured outputs exactly as specified.\n"
    "Tool names, argument keys and enumerated values follow the tool schema. "
    "Use the canonical database values for tool arguments, including English "
    "names and addresses. Keep IDs, codes, email addresses, phone numbers and "
    "postal codes in their specified format."
)

# v2 : agent_guidance.localized_transfer_policy
ENGLISH_TRANSFER_LINE = "YOU ARE BEING TRANSFERRED TO A HUMAN AGENT. PLEASE HOLD ON."

# --- Utilisateur (v2 : guidelines._DIRECTIVE et _REMINDER, mode texte) ---
# Adaptation : sans persona, les phrases « native speaker from <origin> » et
# « persona guidelines » sont retirées, et « NOT in English » devient « in
# <langue> » pour que la condition anglaise reçoive le même texte.
USER_LANGUAGE_DIRECTIVE = """## LANGUAGE OF THE CONVERSATION (MANDATORY)

These guidelines and your scenario are written in English for precision. The conversation itself is in {language}: every message you write to the agent MUST be in {language}.
- Never switch to another language because your instructions are in English. Express any scenario wording you need in natural, written {language} — do not translate literally.
- Write {language} with its native orthography, script, diacritics, and punctuation.
- Concrete values (names, IDs, emails, confirmation codes, flight numbers, dates, amounts) stay exactly as written in your scenario.
- Special tokens (###STOP###, ###TRANSFER###, ###OUT-OF-SCOPE###) are control signals, not message content: when the guidelines call for one, emit it verbatim, exactly as written."""

USER_LANGUAGE_REMINDER = """## FINAL REMINDER
Every message you write to the agent is in {language}.
Special tokens (###STOP###, ###TRANSFER###, ###OUT-OF-SCOPE###) stay verbatim, in ASCII, exactly as written."""

# Emplacement de la directive dans les consignes utilisateur (comme en v2).
USER_DIRECTIVE_ANCHOR = "## Core"


def get_conversation_language() -> Optional[str]:
    """Code de langue demandé, ou None si la variable est absente ou vide."""
    value = os.environ.get(ENV_VAR, "").strip().lower()
    if not value:
        return None
    if value not in LANGUAGES:
        raise ValueError(
            f"{ENV_VAR}={value!r} non supporté. Valeurs : {sorted(LANGUAGES)}"
        )
    return value


def _language() -> Optional[Language]:
    code = get_conversation_language()
    return None if code is None else LANGUAGES[code]


def agent_policy(policy: str) -> str:
    """Politique vue par l'agent : phrase de transfert traduite + consigne de
    langue à la fin (v2 : runner/build.py:agent_domain_policy)."""
    lang = _language()
    if lang is None:
        return policy
    if lang.name != "English":
        if lang.transfer_line is not None:
            policy = policy.replace(ENGLISH_TRANSFER_LINE, lang.transfer_line)
        else:
            policy = policy.replace(
                f"send the message '{ENGLISH_TRANSFER_LINE}' to the user",
                "tell the user in the call's language that they are being "
                "transferred to a human agent and should hold",
            )
    guidance = AGENT_LANGUAGE_GUIDANCE.format(language=lang.name, script=lang.script)
    return f"{policy}\n\n{guidance}"


def user_guidelines(guidelines: str) -> str:
    """Consignes utilisateur avec la directive de langue insérée avant
    « ## Core… » (en tête si ce titre est absent)."""
    lang = _language()
    if lang is None:
        return guidelines
    directive = USER_LANGUAGE_DIRECTIVE.format(language=lang.name) + "\n\n"
    i = guidelines.find(USER_DIRECTIVE_ANCHOR)
    if i < 0:
        return directive + guidelines
    return guidelines[:i] + directive + guidelines[i:]


def user_reminder() -> str:
    """Rappel final ajouté après le scénario ("" si non défini)."""
    lang = _language()
    return "" if lang is None else USER_LANGUAGE_REMINDER.format(language=lang.name)


def greeting(default: str) -> str:
    """Premier message de l'agent : `default` si la variable n'est pas définie."""
    lang = _language()
    return default if lang is None else lang.greeting
