print(">>> LOADED MAIN.PY <<<")

from fastapi import FastAPI, HTTPException

from services.deal_services import get_all_deals
from services.deal_services import delete_all_deals
from app.auth import authenticate
from app.tenancy import get_tenant
from app.tool_grants import can_access
from app.audit import write_audit_log

app = FastAPI(
    title="CRM MCP Integration",
    version="1.0.0",
    description="A secure CRM integration layer for AI Agents."
)


@app.get("/")
def home():
    return {
        "message": "CRM MCP Integration Server is Running 🚀"
    }

@app.get("/deals")
def fetch_all_deals():

    print("===================================")
    print("INSIDE /DEALS API")
    print("===================================")

    user = authenticate()

    tenant_id = get_tenant(user)

    write_audit_log(
        user=user["name"],
        tenant_id=tenant_id,
        action="search_deals",
        status="Success"
    )

    deals = get_all_deals()

    return {
        "tenant_id": tenant_id,
        "user": user["name"],
        "data": deals
    }

@app.post("/deals/delete")
def delete_deals():

    return delete_all_deals()
