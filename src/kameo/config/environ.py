from smart_env import SmartEnv

CONFIG = {
    "DEBUG": (bool, False, True, False, "Enable/Disable debug mode"),
    "DATABASE_URL": (str, "", "", True, "Database connection URL style"),
    "ALLOWED_HOSTS": (list, [], ["127.0.0.1", "localhost"], True, "The hosts allowed")
}

env = SmartEnv(**CONFIG)
