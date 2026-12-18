


import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from WerBinIch.models.base import Base
from WerBinIch.models.game_participation import Game_Participation
from WerBinIch.models.player import Player

if TYPE_CHECKING:
    from .game_participation import GameParticipation


class Game(Base):
    __tablename__ = "game"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[String] = mapped_column(String, nullable=False)
    created_at: Mapped[DateTime] = mapped_column(default=lambda: datetime.now(datetime.timezone.utc))
    closed_at: Mapped[DateTime | None] = mapped_column(DateTime, nullable=True)
    is_active: Mapped[bool] = mapped_column(default=False)
    game_participations: Mapped[list["Game_Participation"]] = relationship(back_populates="game")
