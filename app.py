import streamlit as st
import pandas as pd
import plotly.express as px

# 페이지 설정
st.set_page_config(
    page_title="MovieMate",
    page_icon="🎬",
    layout="wide"
)

# 데이터 불러오기
df = pd.read_csv("movies.csv")

# 제목
st.title("🎬 MovieMate")
st.subheader("영화 취향 기반 추천 웹앱")

# 메뉴
menu = st.sidebar.selectbox(
    "메뉴 선택",
    ["홈", "영화 추천", "데이터 분석"]
)

# 홈
if menu == "홈":

    st.header("환영합니다!")

    st.write("""
    MovieMate는 사용자의 영화 취향을 기반으로
    영화를 추천해주는 서비스입니다.
    """)

    st.image(
        "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba",
        width=700
    )

# 영화 추천
elif menu == "영화 추천":

    st.header("🎥 영화 추천")

    genre = st.selectbox(
        "좋아하는 장르를 선택하세요",
        df["genre"].unique()
    )

    result = df[df["genre"] == genre]

    st.success(f"{genre} 장르 추천 결과")

    for _, row in result.iterrows():
        st.write(
            f"⭐ {row['title']} | 평점 {row['rating']} | {row['year']}"
        )

# 데이터 분석
elif menu == "데이터 분석":

    st.header("📊 영화 데이터 분석")

    fig = px.bar(
        df,
        x="title",
        y="rating",
        color="genre",
        title="영화별 평점"
    )

    st.plotly_chart(fig)

    pie = px.pie(
        df,
        names="genre",
        title="장르 분포"
    )

    st.plotly_chart(pie)
