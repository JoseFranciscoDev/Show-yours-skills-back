from datetime import datetime

from sqlalchemy import String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, registry

#from settings import settings

table_registry = registry()
engine = create_engine("sqlite://", echo=True)


class Base(DeclarativeBase):
    pass

@table_registry.mapped_as_dataclass
class User(Base):
    __tablename__ = "users_table"
    
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    username: Mapped[str] = mapped_column(String(150), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now())
    update_at: Mapped[datetime] = mapped_column(onupdate=datetime.now(), init=False)
