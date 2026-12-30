"""Create a new local administrator without publishing a shared password."""
from getpass import getpass
import auth
import models
from database import Base, SessionLocal, engine


def main():
    Base.metadata.create_all(bind=engine)
    email = input("New administrator email: ").strip().casefold()
    if "@" not in email or email == "admin@internhub.com":
        raise SystemExit("Use your own email address.")
    with SessionLocal() as db:
        if db.query(models.User).filter_by(email=email).first():
            raise SystemExit("That account exists. No changes made.")
        password = getpass("New password (12 or more characters): ")
        if len(password) < 12 or len(password.encode()) > 72 or password != getpass("Repeat password: "):
            raise SystemExit("Passwords must match and fit in 72 UTF-8 bytes.")
        db.add(models.User(email=email, role="admin", hashed_password=auth.hash_password(password)))
        db.commit()
    print("Administrator created.")


if __name__ == "__main__":
    main()
