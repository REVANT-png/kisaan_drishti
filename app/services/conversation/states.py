import enum

class ConversationState(str, enum.Enum):
    START = "start"
    LANGUAGE_SELECTION = "language_selection"
    GREETING = "greeting"
    REGISTRATION_NAME = "registration_name"
    REGISTRATION_LOCATION = "registration_location"
    REGISTRATION_CROPS = "registration_crops"
    ADVISORY_LISTEN = "advisory_listen"
    ADVISORY_PROCESSING = "advisory_processing"
    ADVISORY_RESPONSE = "advisory_response"
    CLARIFICATION = "clarification"
    FEEDBACK = "feedback"
    GOODBYE = "goodbye"
