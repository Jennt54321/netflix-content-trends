import sys
from pathlib import Path

# Ensure repo root is on path when run as script (e.g. python notebooks/recommendation.py)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nltk.tokenize import PunktSentenceTokenizer
from rake_nltk import Rake
from src import data_cleaning as dc
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

_REPO_ROOT = Path(__file__).resolve().parent.parent
english_tokenizer = PunktSentenceTokenizer()
df = pd.read_csv(_REPO_ROOT / "dataset" / "netflix_titles.csv")
df = dc.dealing_with_null(df) #處理 null 以及重複的值（除了 title, description, show_id 只要有 null 就全部刪除）其餘都以空值取代
df = dc.convert_date_added_to_datetime(df)
df = dc.convert_cast_and_director(df)
df = dc.convert_listed_in(df)

movie_df = df.groupby('type').get_group('Movie')
tv_df = df.groupby('type').get_group('TV Show')

def movie_recommendation_system(title, df, top_n):
    new_df = df[['title','director','cast','country','rating','listed_in','description']].copy()
    
    def extract_keywords(text):
        r = Rake(sentence_tokenizer=english_tokenizer.tokenize) 
        r.extract_keywords_from_text(text)
        return list(r.get_word_degrees().keys())

    new_df.loc[:, 'Key_words'] = new_df['description'].apply(extract_keywords)

    def combine_columns(row):
        text = ''
        for col in ['title','director','cast','country','rating','listed_in','Key_words']:
            value = row[col]
            if isinstance(value,list):
                text += ' '.join(value) + ' '
            else:
                text += value + ' '
        return text.strip()
        
    new_df.loc[:, 'Bags_of_words'] = new_df.apply(combine_columns, axis=1)
    new_df = new_df.drop(columns = ['director','cast','country','rating','listed_in','description','Key_words'])

    def build_tfidf_similarity_matrix(df):
        tfidf = TfidfVectorizer(stop_words='english')
        tfidf_matrix = tfidf.fit_transform(df['Bags_of_words'])
        similarity = cosine_similarity(tfidf_matrix)
        return similarity

    def recommend(title,df,top_n):
        similarity_matrix = build_tfidf_similarity_matrix(df)
        title = title.lower().strip()
        indices = pd.Series(df.index, index=df['title'].str.lower())
        if title not in indices:
            return f"Title '{title}' not found in dataset."

        idx = indices[title]
        sorted_similarity = pd.Series(similarity_matrix[idx]).sort_values(ascending=False)
        top_indexes = sorted_similarity.iloc[1:top_n+1].index
        return df.loc[top_indexes,'title'].tolist()
    
    return recommend(title,new_df,top_n)

if __name__ == '__main__':
    # 這邊開始讓使用者輸入
    title = input("請輸入你想要查詢的電影名稱：")
    top_n = input("請輸入想要推薦的前幾個項目數量：")
    try:
        top_n = int(top_n)
        recommendations = movie_recommendation_system(title, movie_df, top_n)
        print("推薦結果如下：")
        print(recommendations)
    except ValueError:
        print("請輸入正確的數字格式！")

