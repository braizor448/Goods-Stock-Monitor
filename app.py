import streamlit as st
import requests

from database import init_db, add_product, get_products, delete_product, update_product_status, update_product_active
from stock_checker import check_stock
from apscheduler.schedulers.background import BackgroundScheduler
from winotify import Notification

st.set_page_config(
    page_title="Goods Stock Monitor",
    layout = "wide"
)

init_db()

def send_notification(product_name):
    toast = Notification(
        app_id="Goods Stock Monitor",
        title="Notification",
        msg=f"{product_name} can buy now！",
        duration="short"
    )

    toast.show()

def check_products():
    products = get_products()

    for product in products:
        if not product["is_active"]:
            continue

        try:
            status = check_stock(product["url"])
#OUT_OF_STOCK
            if product["status"] == "OUT_OF_STOCK" and status == "IN_STOCK":
                send_notification(product["name"])

            update_product_status(product["id"], status)

        except requests.RequestException:
            update_product_status(product["id"], "UNKNOWN")

def scheduled_stock_check():
    print("Updated")
    check_products()

@st.cache_resource
def start_scheduler():
    scheduler = BackgroundScheduler(daemon=True)

    scheduler.add_job(
        scheduled_stock_check,
        trigger="interval",
        minutes=1,
        id="stock_check",
        replace_existing=True
    )

    scheduler.start()
    return scheduler
start_scheduler()

st.title("Goods Stock Monitor")

st.header("add_goods")

product_name = st.text_input("goods_name")
product_url = st.text_input("goods_URL")

if st.button("add"):
    if product_name and product_url:
        add_product(product_name, product_url)
        st.success(f" {product_name} added")
    else:
        st.warning("入力してください")

st.header("list")
if st.button("update"):
    check_products()
    st.success("updated")
#update time
@st.fragment(run_every="30s")
def show_products():
    products = get_products()
    if  products:

        for product in products:
            st.write(f"名前：{product['name']}")
            st.write(f"URL：{product['url']}")
            st.write(f"状態：{product['status']}")

            active = st.checkbox(
                "watching",
                value=bool(product["is_active"]),
                key=f"active_{product['id']}"
            )

            if active != bool(product["is_active"]):
                update_product_active(product["id"], int(active))
                st.rerun()

            if product["last_checked"]:
                st.caption(f"最終確認：{product['last_checked']}")
            else:
                st.caption("未確認")

            if st.button("删除商品", key=f"delete_{product['id']}"):
                delete_product(product["id"])
                st.rerun()

            st.divider()

    else:
        st.info("何もないよ今")

show_products()

