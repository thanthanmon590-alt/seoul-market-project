import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="서울시 골목상권 매출과 생활인구 분석",
    layout="wide"
)

st.title("서울시 골목상권 매출과 생활인구의 관계 분석")

st.write(
    "서울시 골목상권의 매출 데이터와 생활인구 데이터를 활용하여 "
    "업종별·상권별 매출과 생활인구와 매출의 관계를 분석한 대시보드입니다."
)

industry_top10 = pd.read_csv("industry_top10.csv")
market_top10 = pd.read_csv("market_top10.csv")
sales_population = pd.read_csv("sales_population.csv")

industry_top10["total_sales"] = pd.to_numeric(industry_top10["total_sales"], errors="coerce")
market_top10["total_sales"] = pd.to_numeric(market_top10["total_sales"], errors="coerce")
sales_population["total_sales"] = pd.to_numeric(sales_population["total_sales"], errors="coerce")
sales_population["avg_population"] = pd.to_numeric(sales_population["avg_population"], errors="coerce")

st.header("1. 업종별 매출 Top 10")
st.write("서울시 골목상권에서 매출 규모가 큰 업종을 확인합니다.")

industry_chart = industry_top10.set_index("industry_name")["total_sales"]
st.bar_chart(industry_chart)

st.dataframe(industry_top10, use_container_width=True)

st.header("2. 상권별 매출 Top 10")
st.write("매출 규모가 큰 상권을 확인합니다.")

market_chart = market_top10.set_index("market_name")["total_sales"]
st.bar_chart(market_chart)

st.dataframe(market_top10, use_container_width=True)

st.header("3. 생활인구와 매출의 관계")
st.write("생활인구가 많은 상권일수록 매출도 높은지 산점도로 확인합니다.")

st.scatter_chart(
    sales_population,
    x="avg_population",
    y="total_sales"
)

st.dataframe(sales_population, use_container_width=True)

st.header("분석 요약")
st.write(
    """
이 대시보드는 서울시 골목상권의 매출 데이터와 생활인구 데이터를 연결하여 분석하였다.
업종별 매출 Top 10을 통해 매출이 높은 업종을 확인할 수 있고,
상권별 매출 Top 10을 통해 매출 규모가 큰 상권을 비교할 수 있다.
또한 생활인구와 매출의 관계를 산점도로 확인하여, 생활인구가 많은 지역이 실제로 매출도 높은지 살펴볼 수 있다.
"""
)
