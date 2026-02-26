"""
Configuration management for neuroevolutionary trading system.
Centralizes all parameters for reproducibility and easy tuning.
"""
import os
from dataclasses import dataclass
from typing import Dict, Any, Optional
import yaml
from pathlib import Path

@dataclass
class NeuroEvolutionConfig:
    """Neuroevolution algorithm configuration"""
    population_size: int = 100
    generations: int = 50
    mutation_rate: float = 0.15
    crossover_rate: float = 0.7
    elitism_ratio: float = 0.1
    hidden_layers: tuple = (32, 16, 8)
    
@dataclass
class TradingConfig:
    """Trading system configuration"""
    max_position_size: float = 0.1  # 10% of capital per trade
    stop_loss_pct: float = 0.02    # 2% stop loss
    take_profit_pct: float = 0.05  # 5% take profit
    trading_fee: float = 0.001     # 0.1% trading fee
    risk_free_rate: float = 0.02   # 2% annual risk-free rate
    
@dataclass
class DataConfig:
    """Data pipeline configuration"""
    data_source: str = "binance"  # binance, kraken, coinbase
    timeframe: str = "1h"         # 1h, 4h, 1d
    lookback_period: int = 100    # Number of candles for features
    train_test_split: float = 0.8 # 80% train, 20% test
    feature_columns: tuple = (
        'open', 'high', 'low', 'close', 'volume',
        'rsi', 'macd', 'bollinger_upper', 'bollinger_lower',
        'atr', 'volume_profile'
    )

class ConfigManager:
    """Manages configuration loading and validation"""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path or "config/config.yaml"
        self.neuroevolution = NeuroEvolutionConfig()
        self.trading = TradingConfig()
        self.data = DataConfig()
        self._load_from_file()
        
    def _load_from_file(self):
        """Load configuration from YAML file if exists"""
        config_file = Path(self.config_path)
        if config_file.exists():
            try:
                with open(config_file, 'r') as f:
                    config_data = yaml.safe_load(f)
                    
                # Update configurations
                if 'neuroevolution' in config_data:
                    self._update_dataclass(self.neuroevolution, config_data['neuroevolution'])
                if 'trading' in config_data:
                    self._update_dataclass(self.trading, config_data['trading'])
                if 'data' in config_data:
                    self._update_dataclass(self.data, config_data['data'])
                    
                print(f"✓ Loaded configuration from {self.config_path}")
                
            except Exception as e:
                print(f"⚠ Warning: Failed to load config file: {e}")
                print("Using default configuration")
        else:
            print(f"⚠ Config file not found at {self.config_path}, using defaults")
    
    def _update_dataclass(self, dataclass_instance: Any, data: Dict[str, Any]):
        """Update dataclass with dictionary values"""
        for key, value in data.items():
            if hasattr(dataclass_instance, key):
                setattr(dataclass_instance, key, value)
    
    def to_dict(self) -> Dict[str, Any]:
        """Export configuration as dictionary"""
        return {
            'neuroevolution': self.neuroevolution.__dict__,
            'trading': self.trading.__dict__,
            'data': self.data.__dict__
        }
    
    def save(self, path: Optional[str] = None):
        """Save current configuration to file"""
        save_path = path or self.config_path
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        with open(save_path, 'w') as f:
            yaml.dump(self.to_dict(), f, default_flow_style=False)
        
        print(f"✓ Configuration saved to {save_path}")

# Global configuration instance
config = ConfigManager()