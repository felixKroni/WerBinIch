

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from WerBinIch.models.base import Base
from WerBinIch.models.game_participation import Game_Participation

if TYPE_CHECKING:
    from WerBinIch.models.game import Game


class Player(Base):
    __tablename__ = "player"

    __table_args__ = (
        UniqueConstraint( #One player name can only be used once per game
            "game_id",
            "name",
            name="uq_player_name_per_game"
        ),
    )

    
    id: Mapped[Integer] = mapped_column(primary_key=True)
    real_name: Mapped[String] = mapped_column(String(100), nullable=False, unique=False)
    game_participations: Mapped[list["Game_Participation"]] = relationship(back_populates="player")




