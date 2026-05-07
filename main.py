import time

from core.listen import recognizer, mic, listen
from core.speak import speak
from core.brain import ask_ai
from core.intent import classify_intent
from core.context import add_to_context, get_context
from core.tool_dispatcher import dispatch_tool
from core.personality import format_response

from logger import log_event

from core.command_processor import clean_command
from core.action_router import split_actions


with mic as source:
    recognizer.adjust_for_ambient_noise(
        source,
        duration=1
    )


WAKE_WORD = "assistant"

ACTIVE_TIMEOUT = 60

assistant_active = False

last_active_time = 0

pending_action = None


CONFIRM_WORDS = [
    "yes",
    "confirm",
    "do it",
    "continue",
    "okay"
]

CANCEL_WORDS = [
    "no",
    "cancel",
    "stop",
    "never mind"
]


def execute(command,confirmed=False):

    global pending_action

    try:

        command = clean_command(command)

        if not command:
            return

        # Dangerous actions requiring confirmation
        dangerous_actions = [
            "shutdown",
            "restart",
            "lock pc",
            "lock computer"
        ]
        if not confirmed:

          for action in dangerous_actions:

            if action in command:

                pending_action = command

                speak(
                    f"Are you sure you want to "
                    f"{action}?"
                )

                return

        # Multi-action routing
        actions = split_actions(command)

        if len(actions) > 1:

            for action in actions:

                execute(action, confirmed=True)

            return

     

        log_event(
            f"Command received: {command}"
        )

        result = classify_intent(command)

        if not result or "|" not in result:

            intent = "ai"
            target = command
            mode = None

        else:

            parts = result.split("|")

            intent = parts[0].strip()

            mode = None
            target = command

            if intent == "browser" and len(parts) == 3:

                mode = parts[1].strip()

                target = parts[2].strip()

            elif len(parts) > 1:

                target = parts[1].strip()

        log_event(
            f"Intent: {intent} | "
            f"Target: {target} | "
            f"Mode: {mode}"
        )

        tool_response = dispatch_tool(
            intent,
            target,
            mode
        )

        if tool_response:

            speak(
                format_response(tool_response)
            )

            return

        # AI fallback
        context = get_context()

        enhanced_prompt = f"""
You are a professional AI voice assistant.

Your behavior rules:
- Speak naturally and confidently
- Keep responses concise
- Avoid robotic wording
- Respond like a premium AI assistant
- Maintain conversational continuity
- Be helpful and intelligent
- Never overexplain unless asked
- For factual questions, answer clearly and directly
- Keep spoken answers under 2 sentences whenever possible

Conversation history:
{context}

Current user request:
{command}

Assistant response:
"""

        response = ask_ai(enhanced_prompt)

        if not response:

            speak(
                "I'm having trouble "
                "connecting right now."
            )

            return

        add_to_context(
            command,
            response
        )

        speak(
            format_response(response)
        )

    except Exception as e:

        log_event(
            f"Execution Error: {e}"
        )

        speak(
            "Something went wrong, "
            "but I'm still here."
        )


def main():

    global assistant_active
    global last_active_time
    global pending_action

    speak(
        "Assistant is running in standby mode."
    )

    # Calibrate microphone once
    with mic as source:

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

    while True:

        try:

            text = listen()

            if not text:
                continue

            text = text.lower()

            current_time = time.time()

            # Confirmation flow
            if pending_action:

                if text in CONFIRM_WORDS:

                    action = pending_action

                    pending_action = None

                    execute(action, confirmed=True)

                    continue

                elif text in CANCEL_WORDS:

                    speak("Cancelled.")

                    pending_action = None

                    continue

                else:

                    speak(
                        "Please say yes to confirm "
                        "or no to cancel."
                    )

                    continue

            # Exit command
            if "exit" in text:

                speak(
                    "Goodbye. Talk to you later."
                )

                break

            # Wake word activation
            if WAKE_WORD in text:

                assistant_active = True

                last_active_time = current_time

                command = text.replace(
                    WAKE_WORD,
                    ""
                ).strip()

                if command:

                    execute(command)

                else:

                    speak("Yes?")

                continue

            # Active session mode
            if assistant_active:

                # Timeout handling
                if (
                    current_time - last_active_time
                    > ACTIVE_TIMEOUT
                ):

                    assistant_active = False

                    print(
                        "Assistant returned "
                        "to standby mode."
                    )

                    continue

                execute(text)

                last_active_time = current_time

        except Exception as e:

            log_event(
                f"Main Loop Error: {e}"
            )

            speak(
                "Something went wrong, "
                "but I'm still here."
            )


if __name__ == "__main__":
    main()