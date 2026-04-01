import argparse
import yaml
import sys
import os

sys.path.insert(0, os.environ["PROJECT_ROOT"]) # needed for when running as job
from src.utils.utils import get_strategy, load_market_config


def main():
    parser = argparse.ArgumentParser()

    # 1. input: env (dev, staging, prod) + market/bu (ex: sg_cg)
    parser.add_argument("--market_bu", required=True)
    parser.add_argument("--env", required=True)
    args = parser.parse_args()

    # 2. get market/bu specific configuration
    config = load_market_config(args.market_bu)
    config['catalog'] = f"polaris_{args.env}_{args.market_bu}"

    # 3. execute market/bu specific strategy
    strategy = get_strategy("segmentation", args.market_bu, config)
    
    strategy.run_pipeline()


if __name__ == "__main__":
    main()
