from datetime import datetime


def write_audit_log(
    user,
    tenant_id,
    action,
    status
):

    log = {
        "timestamp": datetime.now().isoformat(),
        "user": user,
        "tenant_id": tenant_id,
        "action": action,
        "status": status
    }

    print("AUDIT LOG")

    print(log)