from sqlalchemy.orm import Session

from app.models.denomination import Denomination


def calculate_change(
    balance: int,
    db: Session,
) -> list[dict]:
    """
    Calculate exact change using the denominations currently
    available in the database.
    """

    if balance < 0:
        raise ValueError("Balance cannot be negative.")

    if balance == 0:
        return []

    denominations = (
        db.query(Denomination)
        .filter(Denomination.available_count > 0)
        .order_by(Denomination.value.desc())
        .all()
    )

    # Backtracking search for an exact combination.
    result = []

    def find_combination(
        index: int,
        remaining: int,
    ) -> bool:
        if remaining == 0:
            return True

        if index >= len(denominations):
            return False

        denomination = denominations[index]

        max_count = min(
            denomination.available_count,
            remaining // denomination.value,
        )

        for count in range(max_count, -1, -1):
            if count > 0:
                result.append(
                    {
                        "value": denomination.value,
                        "count": count,
                    }
                )

            new_remaining = (
                remaining
                - denomination.value * count
            )

            if find_combination(
                index + 1,
                new_remaining,
            ):
                return True

            if count > 0:
                result.pop()

        return False

    if not find_combination(0, balance):
        raise ValueError(
            f"Exact balance cannot be provided for ₹{balance}."
        )

    return result