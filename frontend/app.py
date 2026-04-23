import streamlit as st
import requests
from datetime import datetime

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="保固管理系統", layout="wide")

st.title("保固管理系統")

tab1, tab2, tab3 = st.tabs(["產品管理", "保固註冊", "保固查詢"])

with tab1:
    st.header("產品管理")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("新增產品")
        with st.form("add_product_form"):
            name = st.text_input("產品名稱")
            model = st.text_input("產品型號")
            warranty_months = st.number_input("保固時長 (月)", min_value=1, value=12)
            submitted = st.form_submit_button("新增產品")
            
            if submitted:
                response = requests.post(f"{API_URL}/products/", json={
                    "name": name,
                    "model": model,
                    "warranty_months": warranty_months
                })
                if response.status_code == 200:
                    st.success(f"產品 '{name}' 新增成功！")
                else:
                    st.error("新增產品失敗。")

    with col2:
        st.subheader("管理現有產品")
        try:
            prod_response = requests.get(f"{API_URL}/products/")
            if prod_response.status_code == 200:
                products = prod_response.json()
                if products:
                    product_options = {f"{p['name']} ({p['model']})": p for p in products}
                    selected_product_str = st.selectbox("選擇欲操作的產品", options=list(product_options.keys()))
                    
                    if selected_product_str:
                        selected_product = product_options[selected_product_str]
                        
                        with st.form("edit_product_form"):
                            edit_name = st.text_input("產品名稱", value=selected_product['name'])
                            edit_model = st.text_input("產品型號", value=selected_product['model'])
                            edit_warranty_months = st.number_input("保固時長 (月)", min_value=1, value=selected_product['warranty_months'])
                            
                            update_submitted = st.form_submit_button("更新產品")
                            if update_submitted:
                                put_resp = requests.put(f"{API_URL}/products/{selected_product['id']}", json={
                                    "name": edit_name,
                                    "model": edit_model,
                                    "warranty_months": edit_warranty_months
                                })
                                if put_resp.status_code == 200:
                                    st.success(f"產品 '{edit_name}' 更新成功！請重新整理頁面。")
                                else:
                                    st.error("更新產品失敗。")
                        
                        if st.button("刪除產品", type="primary"):
                            del_resp = requests.delete(f"{API_URL}/products/{selected_product['id']}")
                            if del_resp.status_code == 200:
                                st.success("產品刪除成功！請重新整理頁面。")
                            elif del_resp.status_code == 400:
                                st.error(del_resp.json().get("detail", "刪除失敗。"))
                            else:
                                st.error("刪除產品失敗。")
                else:
                    st.info("找不到任何產品。")
        except requests.exceptions.ConnectionError:
            st.error("無法連線至 API。後端伺服器有在運行嗎？")

    st.markdown("---")
    st.subheader("產品清單")
    if st.button("重新整理產品清單"):
        pass # Streamlit reruns on button click anyway
        
    try:
        response = requests.get(f"{API_URL}/products/")
        if response.status_code == 200:
            products = response.json()
            if products:
                st.table([
                    {
                        "ID": p["id"],
                        "名稱": p["name"],
                        "型號": p["model"],
                        "保固時長 (月)": p["warranty_months"]
                    } for p in products
                ])
            else:
                st.info("找不到任何產品。")
    except requests.exceptions.ConnectionError:
        st.error("無法連線至 API。後端伺服器有在運行嗎？")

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
                    serial_number = st.text_input("產品序號")
                    purchase_date = st.date_input("購買日期", value=datetime.today())
                    customer_contact = st.text_input("客戶聯絡方式 (Email/電話)")
                    
                    submitted = st.form_submit_button("註冊保固")
                    if submitted:
                        payload = {
                            "product_id": product_options[selected_product],
                            "serial_number": serial_number,
                            "purchase_date": purchase_date.strftime("%Y-%m-%d"),
                            "customer_contact": customer_contact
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
    st.header("保固查詢")
    
    serial_query = st.text_input("輸入欲查詢的產品序號")
    if st.button("搜尋"):
        if serial_query:
            try:
                response = requests.get(f"{API_URL}/warranties/{serial_query}")
                if response.status_code == 200:
                    warranty_data = response.json()
                    st.success("找到保固資訊！")
                    
                    product_id = warranty_data["product_id"]
                    prod_resp = requests.get(f"{API_URL}/products/{product_id}")
                    if prod_resp.status_code == 200:
                        product_data = prod_resp.json()
                        st.write(f"**產品:** {product_data['name']} ({product_data['model']})")
                    
                    st.write(f"**產品序號:** {warranty_data['serial_number']}")
                    st.write(f"**購買日期:** {warranty_data['purchase_date']}")
                    st.write(f"**到期日期:** {warranty_data['expiration_date']}")
                    
                    if warranty_data['is_active']:
                        st.success("狀態: 保固中")
                    else:
                        st.error("狀態: 已過期")
                elif response.status_code == 404:
                    st.warning("找不到此序號的保固資訊。")
                else:
                    st.error("查詢保固時發生錯誤。")
            except requests.exceptions.ConnectionError:
                st.error("無法連線至 API。")
