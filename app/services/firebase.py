# import firebase_admin
# from firebase_admin import credentials, firestore
# from app.core.config import settings
# from app.core.logging import log
# import os

# class FirebaseService:
#     _instance = None
#     _db = None

#     @classmethod
#     def initialize(cls):
#         if not firebase_admin._apps:
#             try:
#                 # Check if cert file exists
#                 if os.path.exists(settings.GOOGLE_APPLICATION_CREDENTIALS):
#                     cred = credentials.Certificate(settings.GOOGLE_APPLICATION_CREDENTIALS)
#                     firebase_admin.initialize_app(cred)
#                     log.info("Firebase Admin SDK initialized with service account.")
#                 else:
#                     # Fallback for GCloud environment (Cloud Run etc where creds are auto-detected)
#                     firebase_admin.initialize_app()
#                     log.info("Firebase Admin SDK initialized with default credentials.")
#             except Exception as e:
#                 log.error(f"Failed to initialize Firebase: {e}")
#                 raise e
        
#         cls._db = firestore.client()
#         return cls._db

#     @classmethod
#     def db(cls):
#         if not cls._db:
#             cls.initialize()
#         return cls._db
    







    
import firebase_admin
from firebase_admin import credentials, firestore
from app.core.config import settings
from app.core.logging import log
import os


class FirebaseService:
    _db = None

    @classmethod
    def initialize(cls):
        # 🔴 DISABLE FIREBASE IF NO SERVICE ACCOUNT FILE
        if not settings.GOOGLE_APPLICATION_CREDENTIALS:
            log.warning("Firebase disabled: GOOGLE_APPLICATION_CREDENTIALS not set.")
            cls._db = None
            return None

        if not os.path.exists(settings.GOOGLE_APPLICATION_CREDENTIALS):
            log.warning(
                "Firebase disabled: serviceAccountKey.json not found."
            )
            cls._db = None
            return None

        # 🔴 ONLY INITIALIZE IF FILE EXISTS
        if not firebase_admin._apps:
            try:
                cred = credentials.Certificate(settings.GOOGLE_APPLICATION_CREDENTIALS)
                firebase_admin.initialize_app(cred)
                log.info("Firebase Admin SDK initialized.")
            except Exception as e:
                log.error(f"Firebase init failed: {e}")
                cls._db = None
                return None

        cls._db = firestore.client()
        return cls._db

    @classmethod
    def db(cls):
        if cls._db is None:
            cls.initialize()
        return cls._db
