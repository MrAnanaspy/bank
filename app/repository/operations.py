from datetime import datetime
from decimal import Decimal

from sqlalchemy.orm import Session

from app.enum import CurrencyEnum
from app.models import Operations


def create_operation(
        db: Session,
        wallet_id: int,
        type: str,
        amount: Decimal,
        currency: CurrencyEnum,
        category: str | None = None,
        subcategory: str | None = None
    ) -> Operations:

    operation = Operations(
        wallet_id=wallet_id,
        type=type,
        amount=amount,
        currency=currency,
        category=category,
        subcategory=subcategory
    )

    db.add(operation)
    db.flush()
    return operation


def get_operations_list(
        db: Session,
        wallet_ids: list[int],
        date_from: datetime | None,
        date_to: datetime | None
) -> list[Operations]:
    query = db.query(Operations).filter(Operations.wallet_id.in_(wallet_ids))

    if date_from:
        query = query.filter(Operations.created_at >= date_from)

    if date_to:
        query = query.filter(Operations.created_at <= date_to)

    return query.all()

