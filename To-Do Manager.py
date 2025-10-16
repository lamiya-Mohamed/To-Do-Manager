import streamlit as st

st.title("📝 تطبيق إدارة المهام")

# قائمة المهام (مخزنة في الجلسة)
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ---- إضافة مهمة ----
def add_task():
    task = st.text_input("✏️ اكتب اسم المهمة:")
    if st.button("➕ إضافة مهمة"):
        if task.strip() != "":
            st.session_state.tasks.append({"name": task, "done": False})
            st.success("✅ تم إضافة المهمة بنجاح!")
        else:
            st.warning("⚠️ من فضلك أدخل اسم المهمة أولًا.")

# ---- عرض المهام ----
def view_tasks():
    st.subheader("📋 قائمة المهام:")
    if not st.session_state.tasks:
        st.info("🚫 لا توجد مهام بعد.")
    else:
        for i, task in enumerate(st.session_state.tasks, start=1):
            status = "✔️ تم" if task["done"] else "❌ لم تُنجز بعد"
            st.write(f"{i}. {task['name']} — {status}")

# ---- حذف مهمة ----
def delete_task():
    if st.session_state.tasks:
        delete_index = st.number_input("🗑️ رقم المهمة التي تريد حذفها:", min_value=1, max_value=len(st.session_state.tasks))
        if st.button("حذف المهمة"):
            deleted = st.session_state.tasks.pop(delete_index - 1)
            st.success(f"🗑️ تم حذف المهمة: {deleted['name']}")
    else:
        st.warning("🚫 لا توجد مهام لحذفها.")

# ---- تحديد مهمة كمُنتهية ----
def mark_done():
    if st.session_state.tasks:
        done_index = st.number_input("✅ رقم المهمة التي أنجزتها:", min_value=1, max_value=len(st.session_state.tasks))
        if st.button("تحديد كمُنتهية"):
            st.session_state.tasks[done_index - 1]["done"] = True
            st.success("🎉 أحسنت! تم تحديد المهمة كمُنتهية.")
    else:
        st.warning("🚫 لا توجد مهام لتحديدها.")

# ---- القائمة الرئيسية ----
menu = ["إضافة مهمة", "عرض المهام", "حذف مهمة", "تحديد مهمة كمُنتهية", "خروج"]
choice = st.sidebar.selectbox("📍 اختر عملية:", menu)

if choice == "إضافة مهمة":
    add_task()
elif choice == "عرض المهام":
    view_tasks()
elif choice == "حذف مهمة":
    delete_task()
elif choice == "تحديد مهمة كمُنتهية":
    mark_done()
elif choice == "خروج":
    st.write("👋 تم إغلاق التطبيق، إلى اللقاء!")

