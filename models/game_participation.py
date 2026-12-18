

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from WerBinIch.models.base import Base
from WerBinIch.models.player import Player

if TYPE_CHECKING:
    from WerBinIch.models.game import Game



class Game_Participation(Base):
    __tablename__ = "game_participation"

    __table_args__ = (
        UniqueConstraint( #One player name can only be used once per game
            "game_id",
            "name",
            name="uq_player_name_per_game"
        ),
    )

    game_id: Mapped[Integer] = mapped_column(ForeignKey("game.id"), primary_key=True)
    player_id: Mapped[Integer] = mapped_column(ForeignKey("player.id"))


    has_guessed_correctly: Mapped[bool] = mapped_column(default=False)
    guessing_time_seconds: Mapped[int | None] = mapped_column(nullable=True)
    nickname: Mapped[String | None] = mapped_column(String(100), nullable=True, unique=False) #Optional
    
    game: Mapped["Game"] = relationship(back_populates="game_participations")
    player: Mapped[list["Player"]] = relationship(back_populates="game_participations")

