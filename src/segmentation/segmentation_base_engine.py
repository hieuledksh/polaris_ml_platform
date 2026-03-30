from abc import ABC, abstractmethod
import pandas as pd


class SegmentationBase(ABC):
    """
    Segmentation's Base class.

    All market/bu specific strategies will have to define the following methods:
        - onboard_date: ingest and save data to Databricks.
        - process_features: engineer features for k-means' input. 
        - train_model: training code for k-means. 

    All market/bu specific strategies will have access to their specific config file (in market_bu_config/).
    """
    
    def __init__(self, config: dict):
        self.config = config

    @abstractmethod
    def onboard_data(self) -> pd.DataFrame:
        pass

    @abstractmethod
    def process_features(self, df: pd.DataFrame) -> pd.DataFrame:
        pass

    @abstractmethod
    def train_model(self, df: pd.DataFrame) -> pd.DataFrame:
        pass

    def run_pipeline(self):
        raw_df = self.onboard_data()
        feature_df = self.process_features()
        return self.train_model()
