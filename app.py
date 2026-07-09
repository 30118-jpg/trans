import streamlit as st
from deep_translator import GoogleTranslator

# 페이지 기본 설정
st.set_page_config(page_title="다국어 번역기", page_icon="🌐", layout="centered")

st.title("🌐 다국어 동시 번역기")
st.markdown("한국어를 입력하면 **영어, 일본어, 중국어(간체), 프랑스어**로 동시에 번역해 드립니다.")

# 사용자 입력 받기
text_to_translate = st.text_area("한국어를 입력하세요:", placeholder="여기에 번역할 문장을 적어주세요.", height=150)

# 번역 버튼
if st.button("번역하기"):
    if text_to_translate.strip():
        with st.spinner("번역 중입니다... 잠시만 기다려주세요."):
            try:
                # 각 언어로 번역 수행
                en_text = GoogleTranslator(source='ko', target='en').translate(text_to_translate)
                ja_text = GoogleTranslator(source='ko', target='ja').translate(text_to_translate)
                zh_text = GoogleTranslator(source='ko', target='zh-CN').translate(text_to_translate)
                fr_text = GoogleTranslator(source='ko', target='fr').translate(text_to_translate)

                st.success("번역이 완료되었습니다!")

                # 결과를 2단으로 나누어 깔끔하게 배치
                col1, col2 = st.columns(2)
                
                with col1:
                    st.info(f"**🇺🇸 영어 (English)**\n\n{en_text}")
                    st.info(f"**🇨🇳 중국어 (中文)**\n\n{zh_text}")
                    
                with col2:
                    st.info(f"**🇯🇵 일본어 (日本語)**\n\n{ja_text}")
                    st.info(f"**🇫🇷 프랑스어 (Français)**\n\n{fr_text}")

            except Exception as e:
                st.error(f"번역 중 오류가 발생했습니다: {e}")
    else:
        st.warning("번역할 텍스트를 먼저 입력해주세요.")
