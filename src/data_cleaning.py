import numpy as np
import pandas as pd

df = pd.read_csv('dataset/netflix_titles.csv')

# 處理缺失值與重複資料
# 特定欄位的 null 值以空值取代
# 其餘 column（show_id, title, description) 若有 null 值則整 row 直接刪除，並移除重複的資料列
def dealing_with_null(df):
    df['type'] = df['type'].fillna('')
    df['country'] = df['country'].fillna('')
    df['director'] = df['director'].fillna('')
    df['cast'] = df['cast'].fillna('')
    df['date_added'] = df['date_added'].fillna('')
    df['release_year'] = df['release_year'].fillna('')
    df['rating'] = df['rating'].fillna('')
    df['duration'] = df['duration'].fillna('')
    df['listed_in'] = df['listed_in'].fillna('')
    df = df.dropna()
    df = df.drop_duplicates()
    return df

# 將 date_added 欄位轉換為 datetime 格式
def convert_date_added_to_datetime(df):
    df['date_added'] = pd.to_datetime(df['date_added'].str.strip())
    return df

# 只保留前三位 cast 以及把 cast 跟 director 的名字都變成一串小寫字 
def convert_cast_and_director(df):
    #把 cast 的欄位變成 list
    cast_list = []
    for cast in df['cast']:
        if isinstance(cast,str):
            cast_list.append(cast.split(',')[:3])
        else:
            cast_list.append([])
    df['cast'] = cast_list
    #把 director 的欄位變成 list
    director_list = []
    for director in df['director']:
        if isinstance(director,str):
            director_list.append(director.split(','))
        else: 
            director_list.append([])
    df['director'] = director_list

    #更新 cast 跟 director 變成沒有空白以及大小寫
    for index, row in df.iterrows():
        cleaned_cast = []
        for actor in row['cast']:
            if isinstance(actor, str):
                cleaned_cast.append(actor.lower().replace(' ',''))
        df.at[index,'cast'] = cleaned_cast

        cleaned_director = []
        for person in row['director']:
            if isinstance(person, str):
                cleaned_director.append(person.lower().replace(' ',''))
        df.at[index,'director'] = cleaned_director

    return df

def convert_listed_in(df):
    cleaned_genere = []
    for genere_list in df['listed_in']:
        if isinstance(genere_list,str):
            genere_text_list = genere_list.split(",")
            genere_text = []
            for g in genere_text_list:
                genere_text.append(g.lower().replace(' ',''))
            cleaned_genere.append(genere_text)
        else:
            cleaned_genere.append([])
    df['listed_in'] = cleaned_genere
    return df




