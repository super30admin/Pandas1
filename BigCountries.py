import pandas as pd

def big_countries(world: pd.DataFrame) -> pd.DataFrame:
    big_count=  world[(world['population'] >= 25000000) | (world['area'] >= 3000000)]
    return big_count[['name', 'population', 'area']]

    