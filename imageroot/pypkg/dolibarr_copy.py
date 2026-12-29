#
# Copyright (C) 2026 Nethesis S.r.l.
# SPDX-License-Identifier: GPL-3.0-or-later
#

import os
import agent


def configure(env):
    """Configure a clone, a moved or a restored instance with the settings of its source."""
    # A never configured instance stays so: no service starts and no route is added
    if not env.get("TRAEFIK_HOST"):
        return
    # The admin password is omitted: the copied database keeps it
    result = agent.tasks.run(agent_id=os.environ["AGENT_ID"], action="configure-module", data={
        "host": env["TRAEFIK_HOST"],
        # The DNS may still point to the source: a refused certificate would fail the whole copy
        "lets_encrypt": False,
        "user_domain": env.get("USER_DOMAIN", ""),
        "admin_group": env.get("ADMIN_GROUP", ""),
        "ldap_sync": env.get("LDAP_SYNC") == "True",
        "mail_from": env.get("MAIL_FROM", ""),
        "language": env.get("DOLIBARR_LANGUAGE") or "auto",
    })
    agent.assert_exp(result["exit_code"] == 0, "The configure-module subtask failed!")
