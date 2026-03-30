import importlib
import yaml
import os
from typing import Any

def load_market_config(market_bu: str) -> dict:
    """Helper to load the YAML from the market_bu_config folder."""
    config_path = os.path.join(os.environ["PROJECT_ROOT"], "market_bu_config", f"{market_bu}.yaml")

    with open(config_path, "r") as f:
        return yaml.safe_load(f)
    
def get_strategy(module_name: str, market_bu: str, config: dict) -> Any:
    """
    Dynamically loads the Strategy class for a given market and module.
    Example path: src.segmentation.strategies.sg_cg
    """
    try:
        package_path = f"src.{module_name}.strategies.{market_bu}"
        module = importlib.import_module(package_path)

        class_name = f"{market_bu.upper()}_Strategy"
        strategy_class = getattr(module, class_name)

        return strategy_class(config=config)
        
    except (ImportError, AttributeError) as e:
        raise RuntimeError(f"[Failed Load Strategy] {market_bu} | {module_name}: {e}")


