import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="產品管理後台", layout="wide")

def check_password():
    if "admin_logged_in" not in st.session_state:
        st.session_state["admin_logged_in"] = False

    if not st.session_state["admin_logged_in"]:
        st.subheader("管理員登入")
        with st.form("admin_login_form"):
            username = st.text_input("帳號")
            password = st.text_input("密碼", type="password")
            submitted = st.form_submit_button("登入")
            
            if submitted:
                ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")
                if username == "admin" and password == ADMIN_PASSWORD:
                    st.session_state["admin_logged_in"] = True
                    st.rerun()
                else:
                    st.error("帳號或密碼錯誤")
        return False
    else:
        col1, col2 = st.columns([8, 1])
        with col2:
            if st.button("登出"):
                st.session_state["admin_logged_in"] = False
                st.rerun()
        return True

if check_password():
    st.title("管理員後台")
    
    tab1, tab2, tab3, tab4 = st.tabs(["📊 統計數據", "📋 保固總覽", "📦 產品管理", "👥 消費者管理"])
    
    with tab1:
        st.header("系統統計數據")
        try:
            prod_resp = requests.get(f"{API_URL}/products/")
            warr_resp = requests.get(f"{API_URL}/warranties/")
            # Updated analytics endpoint
            analytics_resp = requests.get(f"{API_URL}/analytics/warranty-registrations")
            
            if prod_resp.status_code == 200 and warr_resp.status_code == 200:
                products = prod_resp.json()
                warranties = warr_resp.json()
                
                col1, col2 = st.columns(2)
                col1.metric("總註冊保固數量", len(warranties))
                col2.metric("總產品型號數量", len(products))
                
                if analytics_resp.status_code == 200:
                    raw_data = analytics_resp.json()
                    if raw_data:
                        df = pd.DataFrame(raw_data)
                        df['purchase_date'] = pd.to_datetime(df['purchase_date'])
                        
                        st.subheader("保固註冊趨勢圖")
                        view_option = st.radio("檢視維度", ["全部 (日)", "月", "年"], horizontal=True)
                        
                        if view_option == "月":
                            df_agg = df.groupby(df['purchase_date'].dt.to_period('M')).size().reset_index(name='count')
                            df_agg['purchase_date'] = df_agg['purchase_date'].dt.to_timestamp()
                        elif view_option == "年":
                            df_agg = df.groupby(df['purchase_date'].dt.to_period('Y')).size().reset_index(name='count')
                            df_agg['purchase_date'] = df_agg['purchase_date'].dt.to_timestamp()
                        else:
                            df_agg = df.groupby('purchase_date').size().reset_index(name='count')
                        
                        fig = px.line(df_agg, x='purchase_date', y='count', 
                                     labels={'purchase_date': '日期', 'count': '註冊數量'},
                                     title=f"保固註冊趨勢 ({view_option})",
                                     markers=True)
                        st.plotly_chart(fig, use_container_width=True)
            else:
                st.error("無法取得統計數據。")
        except requests.exceptions.ConnectionError:
            st.error("無法連線至 API。")

    with tab2:
        st.header("所有消費者保固總覽")
        try:
            warr_resp = requests.get(f"{API_URL}/warranties/")
            prod_resp = requests.get(f"{API_URL}/products/")
            
            if warr_resp.status_code == 200 and prod_resp.status_code == 200:
                warranties = warr_resp.json()
                products = prod_resp.json()
                product_map = {p["id"]: p for p in products}
                
                if warranties:
                    data = []
                    warranty_options = {}
                    for w in warranties:
                        p = product_map.get(w["product_id"], {})
                        p_name = f"{p.get('name', '未知')} ({p.get('model', '未知')})"
                        # Use override if exists, otherwise product default
                        w_months = w.get('warranty_months') if w.get('warranty_months') is not None else p.get('warranty_months', 0)
                        
                        data.append({
                            "ID": w["id"],
                            "消費者 (Owner)": w.get("owner", "未知"),
                            "產品": p_name,
                            "實際保固月數": w_months,
                            "產品序號": w["serial_number"],
                            "購買日期": w["purchase_date"],
                            "到期日期": w.get("expiration_date", ""),
                            "狀態": "保固中" if w.get("is_active", False) else "已過期",
                            "Email": w.get("email", ""),
                            "電話": w.get("phone", ""),
                            "發票號碼": w.get("invoice_number", "")
                        })
                        warranty_options[f"ID: {w['id']} - {w['serial_number']} ({w.get('owner')})"] = w
                    
                    st.dataframe(data, use_container_width=True)
                    
                    st.divider()
                    st.subheader("編輯 / 刪除保固紀錄")
                    with st.container(border=True):
                        selected_w_str = st.selectbox("選擇欲操作的保固", options=list(warranty_options.keys()))
                        if selected_w_str:
                            w_target = warranty_options[selected_w_str]
                            
                            c_edit1, c_edit2 = st.columns(2)
                            with c_edit1:
                                w_edit_purchase_date = st.date_input("購買日期", value=datetime.strptime(w_target["purchase_date"], "%Y-%m-%d"))
                                w_edit_months = st.number_input("自定義保固時長 (月) - 留空則使用產品預設", 
                                                              value=w_target.get("warranty_months") if w_target.get("warranty_months") is not None else 0,
                                                              min_value=0)
                            with c_edit2:
                                w_edit_email = st.text_input("聯絡 Email", value=w_target.get("email", ""))
                                w_edit_phone = st.text_input("聯絡電話", value=w_target.get("phone", ""))
                                w_edit_invoice = st.text_input("發票號碼", value=w_target.get("invoice_number", "") or "")
                            
                            c1, c2 = st.columns(2)
                            with c1:
                                if st.button("更新保固資料", type="primary", use_container_width=True):
                                    payload = {
                                        "product_id": w_target["product_id"],
                                        "owner": w_target["owner"],
                                        "serial_number": w_target["serial_number"],
                                        "purchase_date": w_edit_purchase_date.strftime("%Y-%m-%d"),
                                        "email": w_edit_email,
                                        "phone": w_edit_phone,
                                        "invoice_number": w_edit_invoice if w_edit_invoice else None,
                                        "invoice_file_path": w_target.get("invoice_file_path"),
                                        "warranty_months": w_edit_months if w_edit_months > 0 else None
                                    }
                                    put_resp = requests.put(f"{API_URL}/warranties/{w_target['id']}", json=payload)
                                    if put_resp.status_code == 200:
                                        st.success("保固更新成功！")
                                        st.rerun()
                                    else:
                                        st.error(f"更新失敗: {put_resp.text}")
                            with c2:
                                if st.button("刪除保固紀錄", use_container_width=True):
                                    del_resp = requests.delete(f"{API_URL}/warranties/{w_target['id']}")
                                    if del_resp.status_code == 200:
                                        st.success("保固紀錄刪除成功！")
                                        st.rerun()
                                    else:
                                        st.error("刪除失敗。")
                else:
                    st.info("目前沒有任何保固紀錄。")
        except requests.exceptions.ConnectionError:
            st.error("無法連線至 API。")
            
    with tab3:
        st.header("產品管理")
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("新增產品")
            with st.form("add_product_form"):
                name = st.text_input("產品名稱")
                model = st.text_input("產品型號")
                warranty_months = st.number_input("保固時長 (月)", min_value=1, value=12)
                image_url = st.text_input("產品圖片網址 (選填)")
                submitted = st.form_submit_button("新增產品")
                
                if submitted:
                    response = requests.post(f"{API_URL}/products/", json={
                        "name": name,
                        "model": model,
                        "warranty_months": warranty_months,
                        "image_url": image_url if image_url else None
                    })
                    if response.status_code == 200:
                        st.success(f"產品 '{name}' 新增成功！")
                        st.rerun()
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
                        
                        with st.container(border=True):
                            selected_product_str = st.selectbox("選擇欲操作的產品", options=list(product_options.keys()))
                            
                            if selected_product_str:
                                selected_product = product_options[selected_product_str]
                                
                                edit_name = st.text_input("產品名稱", value=selected_product['name'])
                                edit_model = st.text_input("產品型號", value=selected_product['model'])
                                edit_warranty_months = st.number_input("保固時長 (月)", min_value=1, value=selected_product['warranty_months'])
                                edit_image_url = st.text_input("產品圖片網址 (選填)", value=selected_product.get('image_url') or "")
                                
                                c1, c2 = st.columns(2)
                                with c1:
                                    if st.button("更新產品", type="primary", use_container_width=True):
                                        put_resp = requests.put(f"{API_URL}/products/{selected_product['id']}", json={
                                            "name": edit_name,
                                            "model": edit_model,
                                            "warranty_months": edit_warranty_months,
                                            "image_url": edit_image_url if edit_image_url else None
                                        })
                                        if put_resp.status_code == 200:
                                            st.success("產品更新成功！")
                                            st.rerun()
                                        else:
                                            st.error("更新產品失敗。")
                                with c2:
                                    if st.button("刪除產品", use_container_width=True):
                                        del_resp = requests.delete(f"{API_URL}/products/{selected_product['id']}")
                                        if del_resp.status_code == 200:
                                            st.success("產品刪除成功！")
                                            st.rerun()
                                        elif del_resp.status_code == 400:
                                            st.error(del_resp.json().get("detail", "刪除失敗。"))
                                        else:
                                            st.error("刪除產品失敗。")
            except requests.exceptions.ConnectionError:
                st.error("無法連線至 API。")
                
        st.divider()
        st.subheader("現有產品清單")
        try:
            prod_response = requests.get(f"{API_URL}/products/")
            if prod_response.status_code == 200:
                products = prod_response.json()
                if products:
                    # Optimized with ImageColumn
                    st.dataframe(
                        products, 
                        use_container_width=True,
                        column_config={
                            "image_url": st.column_config.ImageColumn(label="產品圖片")
                        }
                    )
                else:
                    st.info("目前沒有產品")
        except:
            pass
            
    with tab4:
        st.header("消費者管理")
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("新增消費者")
            with st.form("add_consumer_form"):
                c_username = st.text_input("帳號")
                c_password = st.text_input("密碼")
                c_email = st.text_input("Email")
                c_phone = st.text_input("電話")
                submitted = st.form_submit_button("新增消費者")
                
                if submitted:
                    payload = {"username": c_username, "password": c_password, "email": c_email, "phone": c_phone}
                    resp = requests.post(f"{API_URL}/consumers/", json=payload)
                    if resp.status_code == 200:
                        st.success("新增消費者成功！")
                        st.rerun()
                    else:
                        st.error(resp.json().get("detail", "新增失敗。"))
        
        with col2:
            st.subheader("管理現有消費者")
            try:
                resp = requests.get(f"{API_URL}/consumers/")
                if resp.status_code == 200:
                    consumers = resp.json()
                    if consumers:
                        consumer_options = {c["username"]: c for c in consumers}
                        with st.container(border=True):
                            selected_c_str = st.selectbox("選擇欲操作的消費者", options=list(consumer_options.keys()))
                            if selected_c_str:
                                selected_c = consumer_options[selected_c_str]
                                
                                e_email = st.text_input("Email", value=selected_c["email"])
                                e_phone = st.text_input("電話", value=selected_c["phone"])
                                e_pass = st.text_input("密碼 (若不修改請留白)", type="password")
                                
                                c1, c2 = st.columns(2)
                                with c1:
                                    if st.button("更新消費者", type="primary", use_container_width=True):
                                        payload = {
                                            "username": selected_c["username"],
                                            "email": e_email,
                                            "phone": e_phone,
                                            "password": e_pass if e_pass else ""
                                        }
                                        update_resp = requests.put(f"{API_URL}/consumers/{selected_c['username']}", json=payload)
                                        if update_resp.status_code == 200:
                                            st.success("更新成功！")
                                            st.rerun()
                                        else:
                                            st.error("更新失敗。")
                                with c2:
                                    if st.button("刪除消費者", use_container_width=True):
                                        del_resp = requests.delete(f"{API_URL}/consumers/{selected_c['username']}")
                                        if del_resp.status_code == 200:
                                            st.success("刪除成功！")
                                            st.rerun()
                                        else:
                                            st.error("刪除失敗。")
            except requests.exceptions.ConnectionError:
                st.error("無法連線至 API。")
                
        st.divider()
        st.subheader("現有消費者清單")
        try:
            resp = requests.get(f"{API_URL}/consumers/")
            if resp.status_code == 200:
                consumers = resp.json()
                if consumers:
                    # Remove password from display
                    display_c = [{"ID": c["id"], "帳號": c["username"], "Email": c["email"], "電話": c["phone"]} for c in consumers]
                    st.dataframe(display_c, use_container_width=True)
                else:
                    st.info("目前沒有消費者資料。")
        except:
            pass
