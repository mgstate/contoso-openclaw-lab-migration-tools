"""Lab narrative stub. Not executed by contoso-lab. Contains no secrets.

Shows the advisor API pattern the attacker would notice in the leaked repo:
POST /api/chat with an x-api-key header.

Cloud AI / OpenClaw path only.
"""

# Endpoint pattern (no credentials):
#   POST {MIGRATION_ADVISOR_URL}/api/chat
#   Header: x-api-key: <value from .env, which in this repo is a DECOY>
