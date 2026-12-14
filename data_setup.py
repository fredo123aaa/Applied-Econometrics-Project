"""Build the notebook analysis table from documented source inputs."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / 'dataset'


def merge_project_data(daily, cities, traffic):
    daily, cities, traffic = daily.copy(), cities.copy(), traffic.copy()
    for frame, cols, name in [(daily, ['city', 'station', 'weather'], 'dailyGrouping'), (cities, ['city', 'popDensity', 'population', 'size'], 'cityInfo')]:
        missing = set(cols) - set(frame.columns)
        if missing:
            raise ValueError(f'{name} missing columns: {sorted(missing)}')
    long = traffic.T.reset_index().melt(id_vars='index', var_name='city', value_name='trafficLevel').rename(columns={'index': 'station'})
    for frame, cols in [(daily, ['city', 'station']), (cities, ['city']), (long, ['city', 'station'])]:
        for col in cols:
            frame[col] = pd.to_numeric(frame[col], errors='raise')
            if frame[col].isna().any():
                raise ValueError(f'Missing join identifier: {col}')
    merged = daily.merge(cities[['city', 'popDensity', 'population', 'size']], on='city', how='left', validate='many_to_one')
    merged = merged.merge(long[['city', 'station', 'trafficLevel']], on=['city', 'station'], how='left', validate='many_to_one')
    if merged[['popDensity', 'population', 'size', 'trafficLevel']].isna().any().any():
        raise ValueError('Unmatched city/station metadata or missing covariates; check source files')
    if (merged.popDensity <= 0).any():
        raise ValueError('popDensity must be positive to compute its logarithm')
    merged['weather'] = (merged.weather * 2).round() / 2
    merged['log_popDensity'] = np.log(merged.popDensity)
    return merged


def load_project_data(data_dir=DATA_DIR):
    directory = Path(data_dir)
    paths = [directory / name for name in ('dailyGrouping.feather', 'cityInfo.csv', 'trafficLevels.csv')]
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        raise FileNotFoundError('Missing project inputs: ' + ', '.join(missing) + '. See README.md for source/layout requirements.')
    return merge_project_data(pd.read_feather(paths[0]), pd.read_csv(paths[1]), pd.read_csv(paths[2], index_col=0))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', type=Path, default=DATA_DIR)
    parser.add_argument('--output', type=Path, default=DATA_DIR / 'merged_data.xlsx')
    args = parser.parse_args()
    frame = load_project_data(args.data_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_excel(args.output, index=False)
    print(f'Wrote {len(frame)} rows to {args.output}')
