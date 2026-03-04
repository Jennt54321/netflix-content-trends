import sys
from pathlib import Path

# Ensure repo root is on path when run as script (e.g. python notebooks/EDA.py)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src import data_cleaning as dc
import pandas as pd
import matplotlib.pyplot as plt

_REPO_ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(_REPO_ROOT / "dataset" / "netflix_titles.csv")
df = dc.dealing_with_null(df)
df = dc.convert_date_added_to_datetime(df)

def distribution_tv_movie(df):
    """
    繪製 Netflix 內容中「TV Show」與「Movie」類型的比例圓餅圖。
    參數:
        - df (pandas.DataFrame): 包含 Netflix 內容資料的 DataFrame，需包含 'type' 欄位（例如 'Movie', 'TV Show'）。
    功能說明:
        - 計算各類型（Movie, TV Show）所佔比例。
        - 使用紅黑配色（Netflix 主題色）繪製圓餅圖，顯示各類型百分比。
    回傳值:
        - 無（直接顯示圖表）。
    """
    x = df.groupby('type').size() #type(x) = series
    y = len(df)
    r = (x/y).round(3) #type(r) = series

    # 畫圓餅圖
    fig,ax = plt.subplots(figsize=(5, 5))
    wedges, texts, autotexts = ax.pie(
        r,                     # 數值（比例）
        labels=r.index,        # 標籤（Movie, TV Show）
        autopct='%1.1f%%',     # 顯示百分比
        startangle=90,         # 從上方開始畫
        colors=["#b20710", '#221f1f'],  # Netflix 紅與黑
        wedgeprops={'edgecolor': 'white'}
    )
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(12)
    
    ax.set_title("TV Show vs Movie Distribution", fontsize=14, fontweight='bold')
    ax.axis('equal')
    plt.tight_layout()
    plt.show()

def tv_average_season(df):
    """
    繪製 Netflix TV 節目季數的分布直方圖，並印出僅有 1 季的節目比例。
    參數:
        - df (pandas.DataFrame): 包含 Netflix 內容資料的 DataFrame，需包含 'type' 與 'duration' 欄位。
    功能說明:
        - 繪製季數分布的直方圖（紅色，Netflix 主題色）。
        - 計算僅有 1 季的 TV 節目比例並印出。
    回傳值:
        - 無（直接顯示圖表與印出比例）。
    """
    tv_df = df[df['type'] == 'TV Show'].copy()  # 篩選出 TV Show
    tv_df['season_count'] = tv_df['duration'].str.extract(r'(\d+)').astype(float)  # 提取季數
    tv_df['season_count'].plot.hist(bins=15, color='#b20710', edgecolor='white')  # 畫直方圖
    ratio_1_season = (tv_df['season_count'] == 1).mean().round(3) # 僅有 1 季的比例
    print(ratio_1_season)  # 印出比例
    plt.title("Distribution of Season Counts")  # 圖表標題
    plt.xlabel("Number of Seasons")  # X 軸標籤
    plt.ylabel("Frequency")  # Y 軸標籤
    plt.show()  # 顯示圖表

distribution_tv_movie(df)
tv_average_season(df)