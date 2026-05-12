import streamlit as st

st.set_page_config(page_title="EC2 Streamlit Demo", page_icon="🚀")

st.title("EC2 Streamlit 배포 실습")
st.write("이 앱은 AWS EC2에서 실행 중인 Streamlit 앱입니다.")

name = st.text_input("이름을 입력하세요")

if st.button("확인"):
    if name:
        st.success(f"{name}님, EC2 배포가 성공적으로 완료되었습니다!")
        print(f"[LOG] 사용자가 입력한 이름: {name}")
    else:
        st.warning("이름을 입력해주세요.")
        print("[LOG] 이름 없이 버튼이 클릭되었습니다.")

st.write("---")
st.write("브라우저에서 버튼을 누르면 EC2 터미널에 로그가 출력됩니다.")