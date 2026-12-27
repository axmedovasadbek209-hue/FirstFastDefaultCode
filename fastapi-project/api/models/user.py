from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db.connection import Base

class User(Base):

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str] = mapped_column(String(100))
    username: Mapped[str] = mapped_column(String(20), unique=True)
    email: Mapped[str] = mapped_column(String(30), unique=True)

    #One-to-One
    profile: Mapped["Profile"] = relationship(back_populates="user", uselist=False)

    #One-to-Many
    books: Mapped[list["Book"]] = relationship(back_populates="user")



class Profile(Base):
    __tablename__ = "profiles"

    id: Mapped[int] = mapped_column(primary_key=True)
    bio: Mapped[str] = mapped_column(String(200))

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True
    )

    # Many-to-One emas, One-to-One ning teskari tomoni
    user: Mapped["User"] = relationship(
        back_populates="profile"
    )



class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))


    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )


    # Many-to-One
    user: Mapped["User"] = relationship(
        back_populates="books"
    )