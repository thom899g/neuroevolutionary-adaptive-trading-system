"""
Neuroevolutionary Adaptive Trading System
A self-evolving AI trading system using neuroevolutionary algorithms.
"""

__version__ = "1.0.0"
__author__ = "Evolution Ecosystem"
__description__ = "Autonomous trading system with continuous adaptation"

from .config import config
from .data_pipeline import DataPipeline
from .strategy_encoder import StrategyEncoder
from .neuroevolution import NeuroEvolutionEngine
from .trading_engine import TradingEngine
from .firebase_manager import FirebaseManager

__all__ = [
    'config',
    'DataPipeline',
    'StrategyEncoder',
    'NeuroEvolutionEngine',
    'TradingEngine',
    'FirebaseManager'
]