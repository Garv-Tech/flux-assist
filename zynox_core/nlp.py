from rapidfuzz import fuzz


# =========================================================
# INTENT DATABASE
# =========================================================

INTENTS = {

    # =====================================================
    # INTERNET
    # =====================================================

    "check_internet": [

        "check internet",
        "internet status",
        "internet working",
        "is internet working",
        "check wifi",
        "wifi status",
        "network status"
    ],

    "repair_internet": [

        "repair internet",
        "fix internet",
        "internet broken",
        "wifi not working",
        "repair my internet",
        "fix my wifi",
        "reset network",
        "repair wifi",
        "network issue",
        "internet issue",
        "reset internet"
    ],

    "ping_google": [

        "ping google",
        "test connection",
        "check ping",
        "network latency",
        "internet ping"
    ],

    # =====================================================
    # STORAGE
    # =====================================================

    "clean_temp": [

        "clean junk",
        "clean temp",
        "delete temp",
        "remove junk files",
        "clear temporary files",
        "free storage",
        "clean computer"
    ],

    "empty_recycle_bin": [

        "empty recycle bin",
        "clear recycle bin",
        "delete recycle bin files",
        "clean recycle bin"
    ],

    "open_startup": [

        "open startup",
        "startup folder",
        "open startup folder"
    ],

    # =====================================================
    # DESKTOP
    # =====================================================

    "restart_explorer": [

        "refresh desktop",
        "restart explorer",
        "reload desktop",
        "refresh windows",
        "restart desktop"
    ],

    # =====================================================
    # CONVERSATION
    # =====================================================

    "greeting": [

        "hello",
        "hi",
        "hey",
        "good morning",
        "good evening"
    ],

    "how_are_you": [

        "how are you",
        "how are you doing",
        "are you okay",
        "how is it going"
    ],

    "thanks": [

        "thank you",
        "thanks",
        "thank you so much",
        "appreciate it"
    ],

    "who_are_you": [

        "who are you",
        "what are you",
        "tell me about yourself"
    ],

    "what_can_you_do": [

        "what can you do",
        "your features",
        "help me",
        "capabilities",
        "what are your functions"
    ],

    "motivate_me": [

        "motivate me",
        "give motivation",
        "encourage me",
        "i feel lazy",
        "need motivation"
    ],

    "tell_joke": [

        "tell me a joke",
        "say a joke",
        "make me laugh",
        "funny joke"
    ]
}


# =========================================================
# FIND BEST INTENT
# =========================================================

def detect_intent(

    command,

    threshold=70
):

    """
    Detects closest intent
    using fuzzy matching.
    """

    try:

        command = (
            command
            .strip()
            .lower()
        )

        best_intent = None

        best_score = 0

        # Check all intents

        for intent, phrases in (
            INTENTS.items()
        ):

            for phrase in phrases:

                score = (
                    fuzz.partial_ratio(
                        command,
                        phrase
                    )
                )

                if score > best_score:

                    best_score = score

                    best_intent = intent

        # Confidence threshold

        if best_score >= threshold:

            return best_intent

        return None

    except:

        return None


# =========================================================
# SPLIT MULTIPLE COMMANDS
# =========================================================

def split_commands(command):

    """
    Splits combined commands.

    Example:
    'repair internet and clean junk'
    """

    separators = [

        " and ",

        ",",

        " then ",

        "&"
    ]

    commands = [command]

    for separator in separators:

        temp = []

        for cmd in commands:

            split_result = (
                cmd.split(separator)
            )

            temp.extend(split_result)

        commands = temp

    return [

        cmd.strip()

        for cmd in commands

        if cmd.strip()
    ]