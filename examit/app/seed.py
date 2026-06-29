import json
from pathlib import Path
from app.database import SessionLocal, Base, engine
from app.models.user import User
from sqlalchemy import select, func

Base.metadata.create_all(bind=engine)


def seed():
    db = SessionLocal()
    try:
        data = json.loads(Path("app/seed_data.json").read_text(encoding="utf-8"))

        existing_count = db.scalar(select(func.count()).select_from(User))
        if existing_count > 0:
            print("Email already exists")
            return
        
        added = 0
        skipped = 0
        added_emails = set()

        for item in data:
            email = item.get("email")
            if not email or email in added_emails:
                skipped += 1
                continue
                
            user = User(**item)
            db.add(user)
            added_emails.add(email)
            added += 1

        db.commit()
        print(f"вставлено {added}, пропущено {skipped}")
        
    finally:
        db.close()


if __name__ == "__main__":
    seed()