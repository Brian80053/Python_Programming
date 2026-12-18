import streamlit as st
import pandas as pd
from datetime import date

from silver_api import get_news_info,get_rest_api_data
import silver_db

try:
    silver_db.init_db()
    if "init_db" not in st.session_state:
        st.session_state.init_db = True

    st.title("뉴스 검색")
    selected_from = st.date_input("시작일", value=date.today())
    selected_to = st.date_input("끝일", value=date.today())
    search = st.selectbox("검색어를 입력하세요",options=silver_db.autocomplete(),index=None,accept_new_options=True,filter_mode="prefix",placeholder="검색어 입력")
    count = st.slider("개수", 1, 10, 5)
    if st.button("뉴스 조회하기"):
        if search==None:
            st.info("검색어가 없습니다.")
        else:
            silver_db.save_search(search)
            ymd_from = selected_from.strftime("%Y-%m-%d")
            ymd_to = selected_to.strftime("%Y-%m-%d")
            if ymd_from>=ymd_to:
                st.info("시작일이 끝일과 같습니다.")
            else:
                rows = get_news_info(search,ymd_from,ymd_to,count = count)
                if not rows:
                    st.info("해당 일자의 뉴스 정보가 없습니다.")
                else:
                    for i in rows:
                        st.subheader(i['title'])
                        st.write(i['source']['name'])
                        if i['author']!=None:
                            st.write(i['author'])
                        st.link_button(url = i['url'],label = "뉴스 바로 보기")
                        st.text(i['publishedAt'][0:10])
                        st.divider()
    st.divider()
    rows = get_rest_api_data()
    COLUMNS = ["ID","EMAIL", "ZIPCODE", "LAT", "LNG"]
    df = pd.DataFrame(rows, columns=COLUMNS)
    st.dataframe(df, hide_index=True)

except Exception as e:
    st.error(f"뉴스 정보를 가져오지 못했습니다.")
    print(f"에러 메시지: {e}")