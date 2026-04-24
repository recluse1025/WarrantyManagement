import streamlit as st
import requests
from datetime import datetime

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="消費者保固服務平台", layout="wide")

st.title("消費者保固服務平台")

# Login Check
if "user_logged_in" not in st.session_state:
    st.session_state["user_logged_in"] = False
if "username" not in st.session_state:
    st.session_state["username"] = ""

if not st.session_state["user_logged_in"]:
    st.subheader("請登入您的帳號")
    with st.form("login_form"):
        username = st.text_input("帳號")
        password = st.text_input("密碼", type="password")
        submitted = st.form_submit_button("登入")
        if submitted:
            try:
                resp = requests.post(f"{API_URL}/consumers/login", json={"username": username, "password": password})
                if resp.status_code == 200:
                    st.session_state["user_logged_in"] = True
                    st.session_state["username"] = username
                    st.rerun()
                else:
                    st.error("帳號或密碼錯誤。")
            except requests.exceptions.ConnectionError:
                st.error("無法連線至 API。")
else:
    col1, col2 = st.columns([8, 1])
    with col1:
        st.write(f"歡迎回來，{st.session_state['username']}！")
    with col2:
        if st.button("登出"):
            st.session_state["user_logged_in"] = False
            st.session_state["username"] = ""
            st.rerun()
        
    tab1, tab2, tab3 = st.tabs(["我的保固", "保固註冊", "個人資料"])

    with tab1:
        col_h1, col_btn = st.columns([8, 2])
        with col_h1:
            st.header("我的保固清單")
        with col_btn:
            if st.button("🔄 重新整理"):
                pass # Streamlit handles rerun automatically
                
        try:
            response = requests.get(f"{API_URL}/warranties/user/{st.session_state['username']}")
            if response.status_code == 200:
                warranties = response.json()
                if not warranties:
                    st.info("您目前沒有註冊任何保固。")
                else:
                    for w in warranties:
                        prod_resp = requests.get(f"{API_URL}/products/{w['product_id']}")
                        product_data = prod_resp.json() if prod_resp.status_code == 200 else None
                        
                        with st.container(border=True):
                            c1, c2 = st.columns([1, 4])
                            with c1:
                                if product_data and product_data.get("image_url"):
                                    st.image(product_data["image_url"])
                                else:
                                    st.write("*(無產品圖片)*")
                            with c2:
                                if product_data:
                                    st.subheader(f"{product_data['name']} ({product_data['model']})")
                                st.write(f"**產品序號:** {w['serial_number']}")
                                st.write(f"**購買日期:** {w['purchase_date']}")
                                st.write(f"**到期日期:** {w['expiration_date']}")
                                if w.get('invoice_number'):
                                    st.write(f"**發票號碼:** {w['invoice_number']}")
                                if w.get('invoice_file_path'):
                                    st.markdown(f"[檢視發票檔案]({API_URL}{w['invoice_file_path']})")
                                if w['is_active']:
                                    st.success("狀態: 保固中")
                                else:
                                    st.error("狀態: 已過期")
        except requests.exceptions.ConnectionError:
            st.error("無法連線至 API。")

    with tab2:
        st.header("保固註冊")
        try:
            response = requests.get(f"{API_URL}/products/")
            if response.status_code == 200:
                products = response.json()
                product_options = {f"{p['name']} ({p['model']})": p['id'] for p in products}
                
                if product_options:
                    with st.form("register_warranty_form"):
                        selected_product = st.selectbox("選擇產品", options=list(product_options.keys()))
                        serial_number = st.text_input("產品序號*")
                        purchase_date = st.date_input("購買日期", value=datetime.today())
                        email = st.text_input("聯絡 Email*")
                        phone = st.text_input("聯絡電話*")
                        invoice_number = st.text_input("發票號碼 (選填)")
                        invoice_file = st.file_uploader("上傳發票圖檔 (選填)", type=["jpg", "png", "pdf"])
                        
                        submitted = st.form_submit_button("註冊保固")
                        if submitted:
                            if not serial_number.strip():
                                st.error("產品序號不可為空！")
                            elif not email.strip() or not phone.strip():
                                st.error("Email 與電話不可為空！")
                            else:
                                invoice_path = None
                                if invoice_file:
                                    files = {"file": (invoice_file.name, invoice_file.getvalue(), invoice_file.type)}
                                    upload_resp = requests.post(f"{API_URL}/upload/invoice", files=files)
                                    if upload_resp.status_code == 200:
                                        invoice_path = upload_resp.json().get("invoice_file_path")
                                    else:
                                        st.error("發票上傳失敗")
                                
                                payload = {
                                    "product_id": product_options[selected_product],
                                    "owner": st.session_state["username"],
                                    "serial_number": serial_number,
                                    "purchase_date": purchase_date.strftime("%Y-%m-%d"),
                                    "email": email,
                                    "phone": phone,
                                    "invoice_number": invoice_number if invoice_number else None,
                                    "invoice_file_path": invoice_path
                                }
                                reg_response = requests.post(f"{API_URL}/warranties/", json=payload)
                                if reg_response.status_code == 200:
                                    st.success("保固註冊成功！")
                                elif reg_response.status_code == 400:
                                    st.error(reg_response.json().get("detail", "註冊失敗。"))
                                else:
                                    st.error("註冊時發生錯誤。")
                else:
                    st.warning("請先新增產品。")
        except requests.exceptions.ConnectionError:
            st.error("無法連線至 API。")
            
    with tab3:
        st.header("個人資料管理")
        try:
            resp = requests.get(f"{API_URL}/consumers/{st.session_state['username']}")
            if resp.status_code == 200:
                user_data = resp.json()
                with st.form("profile_form"):
                    st.text_input("帳號", value=user_data["username"], disabled=True)
                    new_email = st.text_input("聯絡 Email", value=user_data["email"])
                    new_phone = st.text_input("聯絡電話", value=user_data["phone"])
                    new_password = st.text_input("新密碼 (若不修改請留白)", type="password")
                    
                    if st.form_submit_button("更新資料"):
                        payload = {
                            "username": user_data["username"],
                            "email": new_email,
                            "phone": new_phone,
                            "password": new_password if new_password else ""
                        }
                        update_resp = requests.put(f"{API_URL}/consumers/{user_data['username']}", json=payload)
                        if update_resp.status_code == 200:
                            st.success("個人資料更新成功！請重新整理頁面。")
                        else:
                            st.error("更新失敗。")
                
                st.subheader("危險區域")
                if st.button("刪除帳號", type="primary"):
                    del_resp = requests.delete(f"{API_URL}/consumers/{user_data['username']}")
                    if del_resp.status_code == 200:
                        st.session_state["user_logged_in"] = False
                        st.session_state["username"] = ""
                        st.rerun()
                    else:
                        st.error("刪除帳號失敗。")
        except requests.exceptions.ConnectionError:
            st.error("無法連線至 API。")
