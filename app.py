import streamlit as st
import pdfplumber

st.set_page_config(page_title="Search App", layout="centered")
st.title("🔍 জন্ম তারিখ অনুসন্ধান")

list_type = st.radio("তালিকা বাছাই করুন:", ("পুরুষ", "মহিলা"))
search_dob = st.text_input("আপনার জন্ম তারিখ লিখুন (যেমন: ০১/০১/১৯৯৫)")

if st.button("খুঁজুন"):
    if search_dob:
        file_name = "purus.pdf" if list_type == "পুরুষ" else "mohila.pdf"
        try:
            with st.spinner('অনুসন্ধান চলছে...'):
                with pdfplumber.open(file_name) as pdf:
                    found = False
                    for page in pdf.pages:
                        text = page.extract_text()
                        if text and search_dob in text:
                            lines = text.split('\n')
                            for line in lines:
                                if search_dob in line:
                                    st.success(f"✅ তথ্য পাওয়া গেছে!")
                                    st.info(line)
                                    found = True
                    if not found:
                        st.error("❌ দুঃখিত, এই জন্ম তারিখের কোনো তথ্য নেই।")
        except FileNotFoundError:
            st.error("ফাইলটি খুঁজে পাওয়া যায়নি।")
    else:
        st.warning("আগে জন্ম তারিখ লিখুন।")
