import uuid

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import PlainTextResponse
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import Contact, Message, Tenant

router = APIRouter(prefix="/webhook/whatsapp", tags=["whatsapp"])


@router.get("")
def verificar(
    mode: str = Query(alias="hub.mode"),
    token: str = Query(alias="hub.verify_token"),
    challenge: str = Query(alias="hub.challenge"),
):
    if mode == "subscribe" and token == settings.whatsapp_verify_token:
        return PlainTextResponse(challenge)
    return PlainTextResponse("token invalido", status_code=403)


@router.post("")
async def receber(request: Request, db: Session = Depends(get_db)):
    payload = await request.json()
    salvas = 0
    for entry in payload.get("entry", []):
        for change in entry.get("changes", []):
            value = change.get("value", {})
            pid = value.get("metadata", {}).get("phone_number_id") or "teste"
            tenant_id = uuid.uuid5(uuid.NAMESPACE_DNS, pid)
            if db.get(Tenant, tenant_id) is None:
                db.add(Tenant(id=tenant_id, nome=f"Estabelecimento {pid}"))
                db.flush()
            for msg in value.get("messages", []):
                wa_id = msg.get("from")
                texto = msg.get("text", {}).get("body", "")
                contato = db.query(Contact).filter(
                    Contact.tenant_id == tenant_id, Contact.wa_id == wa_id
                ).first()
                if contato is None:
                    contato = Contact(tenant_id=tenant_id, wa_id=wa_id)
                    db.add(contato)
                    db.flush()
                db.add(Message(tenant_id=tenant_id, contact_id=contato.id,
                               direcao="entrada", texto=texto))
                salvas += 1
    db.commit()
    return {"status": "ok", "salvas": salvas}