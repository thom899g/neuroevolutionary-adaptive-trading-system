"""
Data pipeline for fetching, processing, and feature engineering market data.
Robust error handling and data validation included.
"""
import pandas as pd
import numpy as np
from typing import Tuple, Optional, Dict, Any
import ccxt
import logging
from datetime import datetime, timedelta
import time
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataPipeline:
    """Orchestrates data fetching, cleaning, and feature engineering"""
    
    def __init__(self, config):
        self.config = config
        self.exchange = self._initialize_exchange()
        self.cache_dir = Path("data/cache")
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        
    def _initialize_exchange(self) -> ccxt.Exchange:
        """Initialize exchange connection with error handling"""
        try:
            exchange_class = getattr(ccxt, self.config.data.data_source)
            exchange = exchange_class({
                'enableRateLimit': True,
                'timeout': 30000,
            })
            
            # Test connection
            exchange.load_markets()
            logger.info(f"✓ Connected to {self.config.data.data_source}")
            return exchange
            
        except AttributeError:
            logger.error(f"Exchange {self.config.data.data_source} not found in CCXT")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize exchange