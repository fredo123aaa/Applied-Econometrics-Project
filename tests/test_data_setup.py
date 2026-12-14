import numpy as np
import pandas as pd
import pytest
from data_setup import merge_project_data, load_project_data


def frames():
    return (pd.DataFrame({'city': [1, 1], 'station': [2, 2], 'weather': [.21, .8]}),
            pd.DataFrame({'city': [1], 'popDensity': [10], 'population': [100], 'size': [10]}),
            pd.DataFrame({'2': [7]}, index=pd.Index([1], name='city')))


def test_merge_keeps_observation_count_and_covariates():
    result = merge_project_data(*frames())
    assert len(result) == 2
    assert result.trafficLevel.tolist() == [7, 7]
    np.testing.assert_allclose(result.log_popDensity, np.log(10))
    assert result.weather.tolist() == [0, 1]


def test_duplicate_city_keys_do_not_multiply_rows():
    daily, cities, traffic = frames()
    with pytest.raises(pd.errors.MergeError):
        merge_project_data(daily, pd.concat([cities, cities]), traffic)


def test_missing_metadata_fails_explicitly(tmp_path):
    with pytest.raises(FileNotFoundError, match='cityInfo.csv'):
        load_project_data(tmp_path)
    daily, cities, traffic = frames()
    traffic.index = pd.Index([3], name='city')
    with pytest.raises(ValueError, match='Unmatched'):
        merge_project_data(daily, cities, traffic)


def test_real_input_loader_and_excel_export_cli(tmp_path):
    import subprocess
    import sys
    from pathlib import Path
    daily, cities, traffic = frames()
    daily.to_feather(tmp_path / 'dailyGrouping.feather')
    cities.to_csv(tmp_path / 'cityInfo.csv', index=False)
    traffic.to_csv(tmp_path / 'trafficLevels.csv')
    expected = load_project_data(tmp_path)
    output = tmp_path / 'output' / 'merged_data.xlsx'
    subprocess.run([sys.executable, str(Path(__file__).parents[1] / 'data_setup.py'), '--data-dir', str(tmp_path), '--output', str(output)], check=True, capture_output=True, text=True)
    actual = pd.read_excel(output)
    pd.testing.assert_frame_equal(actual, expected, check_dtype=False)
