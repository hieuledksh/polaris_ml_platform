import pandas as pd

from src.segmentation.segmentation_base_engine import SegmentationBase
from src.segmentation.strategies.sg_cg.ingest_from_edw import ingest
from src.segmentation.strategies.sg_cg.feature_engineering import create_feature
from src.segmentation.strategies.sg_cg.kmeans_training import train_model

class SG_CG_Strategy(SegmentationBase):
    """
    Segmentation strategy for:
        - market: Singapore
        - bu: Consumer Goods
    """
    
    def onboard_data(self) -> pd.DataFrame:
        return ingest(self.config)

    def process_features(self) -> pd.DataFrame:
        return create_feature(self.config)

    def train_model(self) -> pd.DataFrame:
        return train_model(self.config)
